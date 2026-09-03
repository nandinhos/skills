#!/usr/bin/env python3
"""
Script de análise de planilha contábil (Contas a Pagar)
Extrai estrutura, normaliza colunas e gera JSON inicial para análise contábil.
"""

import sys
import json
import openpyxl
from pathlib import Path
from collections import defaultdict


def normalize_column_name(name):
    """Normaliza nomes de colunas para formato técnico."""
    if not name:
        return None

    name = str(name).strip().lower()

    mappings = {
        # Valores
        "vl": "valor",
        "vlr": "valor",
        "amount": "valor",
        "total": "valor",
        "valor devido": "valor_devido",
        "valor pago": "valor_pago",
        "vlr dev": "valor_devido",
        "vlr pag": "valor_pago",
        # Datas
        "dt": "data",
        "venc": "data_vencimento",
        "due": "data_vencimento",
        "data devida": "data_vencimento",
        "data venc": "data_vencimento",
        "data pagto": "data_pagamento",
        "data pagamento": "data_pagamento",
        "data evento": "data_evento",
        "emissão": "data_emissao",
        "competência": "data_competencia",
        # Categorias
        "tipo": "categoria",
        "classe": "categoria",
        "natureza": "categoria",
        "cashflow": "cashflow",
        "cashflow2": "cashflow_2",
        # Status
        "pago": "status",
        "situacao": "status",
        "situation": "status",
        # Identificação
        "nome": "nome",
        "razao": "razao_social",
        "fantasia": "nome_fantasia",
        "cnpj / cpf": "cpf_cnpj",
        "cnpj": "cpf_cnpj",
        "cpf": "cpf_cnpj",
        "fornecedor": "fornecedor",
        "contra-parte": "contra_parte",
        "descrição": "descricao",
        "obs": "observacao",
        # Controle
        "conc.": "conciliado",
        "ctr ref.": "contrato_referencia",
        "# doc. fiscal": "numero_documento",
        "tipo doc. fiscal": "tipo_documento",
    }

    return mappings.get(name, name)


def classify_column_type(normalized_name, sample_values):
    """Classifica tipo de coluna."""
    if not normalized_name:
        return None

    name = normalized_name.lower()

    # Financeira
    if any(x in name for x in ["valor", "vlr", "amount", "total", "vl"]):
        return "financial"

    # Temporal
    if any(x in name for x in ["data", "dt", "venc", "due", "competencia", "emissao"]):
        return "temporal"

    # Categórica
    if any(
        x in name
        for x in ["status", "tipo", "categoria", "cashflow", "natureza", "classe"]
    ):
        return "categorical"

    # Controle
    if any(x in name for x in ["conc", "ref", "numero", "doc"]):
        return "control"

    # Identificação
    if any(
        x in name
        for x in ["nome", "razao", "cnpj", "cpf", "descricao", "favorecido", "contra"]
    ):
        return "identification"

    return "other"


def analyze_sheet(ws, sheet_name):
    """Analisa uma aba da planilha."""
    # Estrategia: linha 2 é header na maioria das planilhas Excel
    # Se linha 1 tem mais headers, usa ela
    row1_values = [cell.value for cell in ws[1]]
    row1_headers = [v for v in row1_values if isinstance(v, str) and len(v.strip()) > 0]

    row2_values = [cell.value for cell in ws[2]]
    row2_headers = [v for v in row2_values if isinstance(v, str) and len(v.strip()) > 0]

    # Se linha 1 tem headers (não dados), usa linha 1
    if len(row1_headers) > len(row2_headers):
        header_row = 1
    else:
        header_row = 2

    headers = [cell.value for cell in ws[header_row]]
    headers = [h.strip() if isinstance(h, str) else h for h in headers]

    data_start = header_row + 1

    # Ler dados de exemplo

    # Limpar headers vazios
    clean_headers = []
    for h in headers:
        if h is not None and str(h).strip():
            clean_headers.append(str(h).strip())
        else:
            clean_headers.append(None)

    # Ler dados de exemplo
    sample_rows = []
    for row_idx in range(data_start, min(data_start + 10, ws.max_row + 1)):
        row = [cell.value for cell in ws[row_idx]]
        sample_rows.append(row[: len(clean_headers)])

    # Analisar cada coluna
    columns = []
    for idx, header in enumerate(clean_headers):
        if not header:
            continue

        normalized = normalize_column_name(header)
        sample_values = [row[idx] for row in sample_rows if idx < len(row)]
        sample_values = [v for v in sample_values if v is not None][:5]

        col_type = classify_column_type(normalized, sample_values)

        columns.append(
            {
                "original_name": header,
                "normalized_name": normalized,
                "type": col_type,
                "sample_values": sample_values,
                "position": idx,
            }
        )

    return {
        "name": sheet_name,
        "total_rows": ws.max_row,
        "data_start_row": data_start,
        "total_columns": len(clean_headers),
        "columns": columns,
    }


def main():
    if len(sys.argv) < 2:
        print("Uso: python analyze_excel.py <arquivo.xlsx>", file=sys.stderr)
        sys.exit(1)

    file_path = Path(sys.argv[1])
    if not file_path.exists():
        print(f"Arquivo não encontrado: {file_path}", file=sys.stderr)
        sys.exit(1)

    wb = openpyxl.load_workbook(file_path, data_only=True)

    result = {"file": str(file_path), "sheets": wb.sheetnames, "analysis": {}}

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        result["analysis"][sheet_name] = analyze_sheet(ws, sheet_name)

    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
