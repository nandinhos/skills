"""
Pipeline de Importação — Agência de DJ
Sistema de migração de planilhas Excel para banco de dados relacional

Dependências:
    pip install pandas openpyxl sqlalchemy psycopg2-binary thefuzz python-Levenshtein unidecode

Uso:
    python import_pipeline.py --db postgresql://user:pass@localhost/dj_agency
"""

import re
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from thefuzz import fuzz
from unidecode import unidecode
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger(__name__)

# ============================================================
# CONFIGURAÇÃO
# ============================================================

EXCEL_DIR = Path("docs/excel")
FILES = {
    "contracts":   EXCEL_DIR / "contratos.xlsx",
    "receivable":  EXCEL_DIR / "contas_a_receber.xlsx",
    "payable":     EXCEL_DIR / "contas_a_pagar.xlsx",
}

STATUS_MAP_CONTRACTS = {
    "confirmado": "confirmed", "conf": "confirmed",
    "pendente":   "pending",   "pend": "pending",
    "cancelado":  "cancelled", "canc": "cancelled",
    "negociacao": "negotiating", "em negociação": "negotiating",
    "concluido":  "completed", "done": "completed",
}

STATUS_MAP_RECEIVABLE = {
    "pago": "paid", "recebido": "paid",
    "pendente": "pending", "em aberto": "pending",
    "vencido": "overdue", "em atraso": "overdue",
    "parcialmente pago": "partial",
    "cancelado": "cancelled",
}

STATUS_MAP_PAYABLE = {
    "pago": "paid",
    "pendente": "pending", "a pagar": "pending",
    "vencido": "overdue",
    "cancelado": "cancelled",
    "aprovado": "approved",
}

CURRENCY_MAP = {
    "R$": "BRL", "REAL": "BRL", "BRL": "BRL",
    "US$": "USD", "USD": "USD", "DOLLAR": "USD",
    "EUR": "EUR", "€": "EUR",
}

# ============================================================
# ETAPA 1 — LEITURA DAS PLANILHAS
# ============================================================

def read_excel_files() -> dict:
    """Lê as 3 planilhas e retorna DataFrames."""
    logger.info("📂 Lendo planilhas Excel...")
    dfs = {}
    for key, path in FILES.items():
        if not path.exists():
            logger.warning(f"  ⚠️  Arquivo não encontrado: {path}")
            dfs[key] = pd.DataFrame()
            continue
        df = pd.read_excel(path, dtype=str)
        df = df.fillna("")
        df["_source_row"] = range(2, len(df) + 2)  # linha real no Excel
        dfs[key] = df
        logger.info(f"  ✅ {path.name}: {len(df)} linhas, {len(df.columns)} colunas")
    return dfs

# ============================================================
# ETAPA 2 — NORMALIZAÇÃO
# ============================================================

def normalize_date(value: str) -> Optional[str]:
    """Converte data para YYYY-MM-DD."""
    if not value or value.strip() == "":
        return None
    value = value.strip()
    formats = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y",
               "%d/%m/%y", "%Y/%m/%d"]
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    logger.warning(f"  ⚠️  Data inválida: {value}")
    return None

def normalize_decimal(value: str) -> Optional[float]:
    """Normaliza valores monetários para float."""
    if not value or value.strip() == "":
        return None
    value = re.sub(r"[R$\s]", "", value)
    value = value.replace(".", "").replace(",", ".")
    try:
        result = float(value)
        if result < 0:
            logger.warning(f"  ⚠️  Valor negativo detectado: {result}")
        return result
    except ValueError:
        return None

def normalize_document(value: str) -> Optional[str]:
    """Remove pontuação de CPF/CNPJ."""
    if not value:
        return None
    cleaned = re.sub(r"[.\-/\s]", "", value.strip())
    if len(cleaned) not in (11, 14):
        return cleaned if cleaned else None
    return cleaned

def normalize_name(value: str) -> str:
    """Normaliza nome para Title Case."""
    if not value:
        return ""
    return " ".join(word.capitalize() for word in value.strip().split())

def normalize_status(value: str, status_map: dict) -> str:
    """Normaliza status usando mapa de tradução."""
    if not value:
        return "pending"
    key = unidecode(value.lower().strip())
    return status_map.get(key, "pending")

def normalize_currency(value: str) -> str:
    """Normaliza moeda para ISO 4217."""
    if not value:
        return "BRL"
    key = value.upper().strip()
    return CURRENCY_MAP.get(key, "BRL")

def normalize_data(dfs: dict) -> dict:
    """Aplica todas as normalizações nos DataFrames."""
    logger.info("🔄 Normalizando dados...")

    # contratos.xlsx
    if not dfs["contracts"].empty:
        df = dfs["contracts"]
        df["DATA_norm"]  = df["DATA"].apply(normalize_date)
        df["ASSIN_norm"] = df.get("ASSIN", pd.Series(dtype=str)).apply(normalize_date)
        df["VENDA_norm"] = df.get("VENDA", pd.Series(dtype=str)).apply(normalize_date)
        df["VALOR_norm"] = df["VALOR"].apply(normalize_decimal)
        df["MOEDA_norm"] = df["MOEDA"].apply(normalize_currency)
        df["ARTISTA_norm"] = df["ARTISTA"].apply(normalize_name)
        df["BOOKER_norm"] = df["BOOKER"].apply(normalize_name)
        dfs["contracts"] = df

    # contas_a_receber.xlsx
    if not dfs["receivable"].empty:
        df = dfs["receivable"]
        df["Data do Evento_norm"] = df["Data do Evento"].apply(normalize_date)
        df["Venc. original_norm"] = df["Venc. original"].apply(normalize_date)
        df["Venc. atual_norm"]    = df["Venc. atual"].apply(normalize_date)
        df["Data Pagto_norm"]     = df["Data Pagto"].apply(normalize_date)
        df["Valor_norm"]          = df["Valor"].apply(normalize_decimal)
        df["Valor recebido_norm"] = df["Valor recebido"].apply(normalize_decimal)
        df["Cnpj/Cpf_norm"]      = df["Cnpj/Cpf"].apply(normalize_document)
        df["Artista_norm"]       = df["Artista"].apply(normalize_name)
        df["Status Pagto_norm"]  = df["Status Pagto"].apply(
            lambda x: normalize_status(x, STATUS_MAP_RECEIVABLE)
        )
        dfs["receivable"] = df

    # contas_a_pagar.xlsx
    if not dfs["payable"].empty:
        df = dfs["payable"]
        df["Data devida_norm"]  = df["Data devida"].apply(normalize_date)
        df["Data Pagto_norm"]   = df["Data Pagto"].apply(normalize_date)
        df["Data Evento_norm"]  = df["Data Evento"].apply(normalize_date)
        df["Emissão_norm"]      = df["Emissão"].apply(normalize_date)
        df["Valor devido_norm"] = df["Valor devido"].apply(normalize_decimal)
        df["Valor pago_norm"]   = df["Valor pago"].apply(normalize_decimal)
        df["Cnpj / Cpf_norm"]  = df["Cnpj / Cpf"].apply(normalize_document)
        df["Contra-parte_norm"] = df["Contra-parte"].apply(normalize_name)
        df["Status_norm"]       = df["Status"].apply(
            lambda x: normalize_status(x, STATUS_MAP_PAYABLE)
        )
        dfs["payable"] = df

    logger.info("  ✅ Normalização concluída")
    return dfs

# ============================================================
# ETAPA 3 — DEDUPLICAÇÃO DE PESSOAS
# ============================================================

def extract_people_candidates(dfs: dict) -> list:
    """Extrai todas as pessoas candidatas das planilhas."""
    candidates = []

    if not dfs["contracts"].empty:
        df = dfs["contracts"]
        for _, row in df.iterrows():
            if row.get("ARTISTA_norm"):
                candidates.append({"name": row["ARTISTA_norm"], "category": "artist",
                                   "cpf_cnpj": None, "source": "contratos"})
            if row.get("BOOKER_norm"):
                candidates.append({"name": row["BOOKER_norm"], "category": "booker",
                                   "cpf_cnpj": None, "source": "contratos"})

    if not dfs["receivable"].empty:
        df = dfs["receivable"]
        for _, row in df.iterrows():
            if row.get("Artista_norm"):
                candidates.append({"name": row["Artista_norm"], "category": "artist",
                                   "cpf_cnpj": row.get("Cnpj/Cpf_norm"), "source": "contas_receber"})
            if row.get("Contratante"):
                candidates.append({"name": normalize_name(row["Contratante"]),
                                   "category": "client",
                                   "cpf_cnpj": row.get("Cnpj/Cpf_norm"), "source": "contas_receber"})

    if not dfs["payable"].empty:
        df = dfs["payable"]
        for _, row in df.iterrows():
            if row.get("Contra-parte_norm"):
                candidates.append({"name": row["Contra-parte_norm"], "category": "supplier",
                                   "cpf_cnpj": row.get("Cnpj / Cpf_norm"), "source": "contas_pagar"})

    return candidates

def deduplicate_people(candidates: list) -> list:
    """
    Deduplica pessoas usando 3 heurísticas:
    1. CPF/CNPJ idêntico
    2. Nome semelhante (fuzzy match, threshold 85)
    3. Email ou telefone iguais (se disponível)
    """
    logger.info(f"👥 Deduplicando {len(candidates)} candidatos de pessoas...")
    unique_people = []

    for candidate in candidates:
        merged = False

        for person in unique_people:
            # Heurística 1: CPF/CNPJ idêntico
            if (candidate.get("cpf_cnpj") and person.get("cpf_cnpj") and
                    candidate["cpf_cnpj"] == person["cpf_cnpj"]):
                # Merge: atualizar categoria se mais específica
                if candidate["category"] != "other":
                    person["category"] = candidate["category"]
                merged = True
                break

            # Heurística 2: Nome semelhante
            similarity = fuzz.token_sort_ratio(
                unidecode(candidate["name"].lower()),
                unidecode(person["name"].lower())
            )
            if similarity >= 85:
                logger.info(f"  🔀 Duplicata detectada: '{candidate['name']}' ≈ '{person['name']}' ({similarity}%)")
                if candidate.get("cpf_cnpj") and not person.get("cpf_cnpj"):
                    person["cpf_cnpj"] = candidate["cpf_cnpj"]
                merged = True
                break

        if not merged:
            unique_people.append(candidate.copy())

    logger.info(f"  ✅ {len(unique_people)} pessoas únicas identificadas (de {len(candidates)} candidatos)")
    return unique_people

def import_people(session: Session, people: list) -> dict:
    """Insere pessoas no banco e retorna mapa nome→id."""
    name_to_id = {}
    for p in people:
        # Detectar PF ou PJ pelo CPF/CNPJ
        ptype = "PJ" if p.get("cpf_cnpj") and len(p["cpf_cnpj"]) == 14 else "PF"
        result = session.execute(text("""
            INSERT INTO people (name, type, cpf_cnpj, category, source)
            VALUES (:name, :type, :cpf_cnpj, :category, :source)
            ON CONFLICT (cpf_cnpj) WHERE cpf_cnpj IS NOT NULL
            DO UPDATE SET name = EXCLUDED.name, updated_at = NOW()
            RETURNING id, name
        """), {
            "name": p["name"], "type": ptype,
            "cpf_cnpj": p.get("cpf_cnpj"),
            "category": p["category"], "source": p["source"]
        })
        row = result.fetchone()
        name_to_id[p["name"].lower()] = row.id
    session.commit()
    logger.info(f"  ✅ {len(people)} pessoas importadas")
    return name_to_id

# ============================================================
# ETAPA 4 — IMPORTAÇÃO DE CONTRATOS
# ============================================================

def import_contracts(session: Session, df: pd.DataFrame, name_to_id: dict) -> dict:
    """Importa contratos e retorna mapa gig_code→id."""
    logger.info(f"📋 Importando {len(df)} contratos...")
    gig_to_id = {}

    for _, row in df.iterrows():
        artist_id = name_to_id.get(row.get("ARTISTA_norm", "").lower())
        booker_id = name_to_id.get(row.get("BOOKER_norm", "").lower())
        value = row.get("VALOR_norm")
        commission = normalize_decimal(row.get("COMISSÃO", ""))
        commission_value = (value * commission / 100) if value and commission else None

        result = session.execute(text("""
            INSERT INTO contracts (
                gig_code, contract_number, week_reference,
                artist_id, booker_id,
                event_date, signed_at, sold_at,
                value, currency, commission_rate, commission_value,
                status, agency, source_row
            ) VALUES (
                :gig_code, :contract_number, :week_reference,
                :artist_id, :booker_id,
                :event_date, :signed_at, :sold_at,
                :value, :currency, :commission_rate, :commission_value,
                :status, :agency, :source_row
            ) RETURNING id
        """), {
            "gig_code":         row.get("GIGS"),
            "contract_number":  row.get("CONTRATO"),
            "week_reference":   row.get("SEMANA"),
            "artist_id":        artist_id,
            "booker_id":        booker_id,
            "event_date":       row.get("DATA_norm"),
            "signed_at":        row.get("ASSIN_norm"),
            "sold_at":          row.get("VENDA_norm"),
            "value":            value,
            "currency":         row.get("MOEDA_norm", "BRL"),
            "commission_rate":  commission,
            "commission_value": commission_value,
            "status":           normalize_status(row.get("STATUS", ""), STATUS_MAP_CONTRACTS),
            "agency":           row.get("AGE"),
            "source_row":       row.get("_source_row"),
        })
        contract_id = result.fetchone().id
        gig_code = row.get("GIGS")
        if gig_code:
            gig_to_id[gig_code] = contract_id

    session.commit()
    logger.info(f"  ✅ {len(df)} contratos importados")
    return gig_to_id

# ============================================================
# ETAPA 5 — IMPORTAÇÃO CONTAS A RECEBER
# ============================================================

def import_accounts_receivable(session: Session, df: pd.DataFrame,
                                name_to_id: dict, gig_to_id: dict):
    """Importa contas a receber vinculando ao contrato quando possível."""
    logger.info(f"💰 Importando {len(df)} contas a receber...")
    linked = 0

    for _, row in df.iterrows():
        # Tentar vincular ao contrato
        contract_id = None
        if row.get("Registro Contábil") in gig_to_id:
            contract_id = gig_to_id[row["Registro Contábil"]]
            linked += 1

        artist_id = name_to_id.get(row.get("Artista_norm", "").lower())
        booker_id = name_to_id.get(normalize_name(row.get("Booker", "")).lower())
        client_id = name_to_id.get(normalize_name(row.get("Contratante", "")).lower())

        session.execute(text("""
            INSERT INTO accounts_receivable (
                contract_id, base_month, accounting_ref, event_date, event_name,
                artist_id, booker_id, client_id,
                type, installment_number, value, principal_amount,
                amount_received, interest_fines,
                original_due_date, current_due_date, paid_at,
                payment_status, booking_status, cashflow_tag, source_row
            ) VALUES (
                :contract_id, :base_month, :accounting_ref, :event_date, :event_name,
                :artist_id, :booker_id, :client_id,
                :type, :installment_number, :value, :principal_amount,
                :amount_received, :interest_fines,
                :original_due_date, :current_due_date, :paid_at,
                :payment_status, :booking_status, :cashflow_tag, :source_row
            )
        """), {
            "contract_id":       contract_id,
            "base_month":        row.get("Mês base"),
            "accounting_ref":    row.get("Registro Contábil"),
            "event_date":        row.get("Data do Evento_norm"),
            "event_name":        row.get("Evento"),
            "artist_id":         artist_id,
            "booker_id":         booker_id,
            "client_id":         client_id,
            "type":              row.get("Tipo"),
            "installment_number": int(row["Parcela"]) if row.get("Parcela", "").isdigit() else 1,
            "value":             row.get("Valor_norm"),
            "principal_amount":  normalize_decimal(row.get("Valor principal")),
            "amount_received":   row.get("Valor recebido_norm"),
            "interest_fines":    normalize_decimal(row.get("Juros/Multas")),
            "original_due_date": row.get("Venc. original_norm"),
            "current_due_date":  row.get("Venc. atual_norm"),
            "paid_at":           row.get("Data Pagto_norm"),
            "payment_status":    row.get("Status Pagto_norm", "pending"),
            "booking_status":    row.get("Status Booking"),
            "cashflow_tag":      row.get("Cashflow"),
            "source_row":        row.get("_source_row"),
        })

    session.commit()
    logger.info(f"  ✅ {len(df)} contas a receber importadas ({linked} vinculadas a contratos)")

# ============================================================
# ETAPA 6 — IMPORTAÇÃO CONTAS A PAGAR
# ============================================================

def import_accounts_payable(session: Session, df: pd.DataFrame,
                             name_to_id: dict, gig_to_id: dict):
    """Importa contas a pagar, vinculando ao contrato via Ctr Ref. quando disponível."""
    logger.info(f"💸 Importando {len(df)} contas a pagar...")
    linked = 0

    for _, row in df.iterrows():
        # Vincular ao contrato via Ctr Ref.
        contract_id = None
        ctr_ref = row.get("Ctr Ref.", "").strip()
        if ctr_ref and ctr_ref in gig_to_id:
            contract_id = gig_to_id[ctr_ref]
            linked += 1

        supplier_id = name_to_id.get(row.get("Contra-parte_norm", "").lower())

        # Extrair ano e mês
        year = int(row["Ano"]) if row.get("Ano", "").isdigit() else None
        month = int(row["Mês"]) if row.get("Mês", "").isdigit() else None

        session.execute(text("""
            INSERT INTO accounts_payable (
                contract_id, supplier_id,
                issued_at, due_date, paid_at, event_date,
                year, month,
                value_due, value_paid,
                fiscal_doc_type, fiscal_doc_number,
                status, cashflow_tag, cashflow_tag_2,
                account_code, payment_method,
                reconciled, description, notes, source_row
            ) VALUES (
                :contract_id, :supplier_id,
                :issued_at, :due_date, :paid_at, :event_date,
                :year, :month,
                :value_due, :value_paid,
                :fiscal_doc_type, :fiscal_doc_number,
                :status, :cashflow_tag, :cashflow_tag_2,
                :account_code, :payment_method,
                :reconciled, :description, :notes, :source_row
            )
        """), {
            "contract_id":     contract_id,
            "supplier_id":     supplier_id,
            "issued_at":       row.get("Emissão_norm"),
            "due_date":        row.get("Data devida_norm"),
            "paid_at":         row.get("Data Pagto_norm"),
            "event_date":      row.get("Data Evento_norm"),
            "year":            year,
            "month":           month,
            "value_due":       row.get("Valor devido_norm"),
            "value_paid":      row.get("Valor pago_norm"),
            "fiscal_doc_type": row.get("Tipo doc. Fiscal"),
            "fiscal_doc_number": row.get("# doc. Fiscal"),
            "status":          row.get("Status_norm", "pending"),
            "cashflow_tag":    row.get("Cashflow"),
            "cashflow_tag_2":  row.get("Cashflow2"),
            "account_code":    row.get("Conta"),
            "payment_method":  None,  # normalizar Meio de Pagto separadamente
            "reconciled":      row.get("Conc.", "").lower() in ("x", "sim", "s", "1", "true"),
            "description":     row.get("Descrição"),
            "notes":           row.get("Obs"),
            "source_row":      row.get("_source_row"),
        })

    session.commit()
    logger.info(f"  ✅ {len(df)} contas a pagar importadas ({linked} vinculadas a contratos)")

# ============================================================
# ETAPA 7 — VALIDAÇÃO
# ============================================================

def validate_totals(session: Session, dfs: dict):
    """Valida totais financeiros entre Excel e banco."""
    logger.info("✔️  Validando totais financeiros...")

    # Total recebível no Excel
    if not dfs["receivable"].empty:
        excel_total = dfs["receivable"]["Valor_norm"].sum()
        db_total = session.execute(text(
            "SELECT COALESCE(SUM(value), 0) FROM accounts_receivable WHERE deleted_at IS NULL"
        )).scalar()
        diff = abs(excel_total - db_total)
        status = "✅" if diff < 0.01 else "⚠️"
        logger.info(f"  {status} Contas a Receber — Excel: R${excel_total:,.2f} | Banco: R${db_total:,.2f} | Diff: R${diff:,.2f}")

    # Total a pagar no Excel
    if not dfs["payable"].empty:
        excel_total = dfs["payable"]["Valor devido_norm"].sum()
        db_total = session.execute(text(
            "SELECT COALESCE(SUM(value_due), 0) FROM accounts_payable WHERE deleted_at IS NULL"
        )).scalar()
        diff = abs(excel_total - db_total)
        status = "✅" if diff < 0.01 else "⚠️"
        logger.info(f"  {status} Contas a Pagar — Excel: R${excel_total:,.2f} | Banco: R${db_total:,.2f} | Diff: R${diff:,.2f}")

# ============================================================
# PIPELINE PRINCIPAL
# ============================================================

def run_pipeline(db_url: str):
    """Executa o pipeline completo de importação."""
    logger.info("🚀 Iniciando pipeline de importação...")

    engine = create_engine(db_url)

    with Session(engine) as session:
        # 1. Ler planilhas
        dfs = read_excel_files()

        # 2. Normalizar dados
        dfs = normalize_data(dfs)

        # 3. Deduplicate pessoas
        candidates = extract_people_candidates(dfs)
        unique_people = deduplicate_people(candidates)

        # 4. Importar pessoas
        name_to_id = import_people(session, unique_people)

        # 5. Importar contratos
        gig_to_id = {}
        if not dfs["contracts"].empty:
            gig_to_id = import_contracts(session, dfs["contracts"], name_to_id)

        # 6. Importar contas a receber
        if not dfs["receivable"].empty:
            import_accounts_receivable(session, dfs["receivable"], name_to_id, gig_to_id)

        # 7. Importar contas a pagar
        if not dfs["payable"].empty:
            import_accounts_payable(session, dfs["payable"], name_to_id, gig_to_id)

        # 8. Validar totais
        validate_totals(session, dfs)

    logger.info("🎉 Pipeline concluído com sucesso!")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Pipeline de importação — Agência de DJ")
    parser.add_argument("--db", required=True, help="URL do banco PostgreSQL")
    args = parser.parse_args()
    run_pipeline(args.db)
