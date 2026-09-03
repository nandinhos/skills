# Anti-Padrões

Registro de anti-padrões identificados e como evitá-los.

---

## Arquitetura

### 1. God Object/Class
- **Problema**: Classe que faz tudo
- **Solução**: Single Responsibility,拆分

### 2. Lava Flow
- **Problema**: Código legacy não documentado
- **Solução**: Refactoring, documentação

### 3. Golden Hammer
- **Problema**: Usar a mesma solução para tudo
- **Solução**: Avaliar opções antes de escolher

### 4. Dependency Hell
- **Problema**: Dependências conflitantes
- **Solução**: Versioning strategy, dependency injection

---

## Código

### 1. Spaghetti Code
- **Problema**: Código sem estrutura
- **Solução**: Refactoring para padrões conhecidos

### 2. Magic Numbers
- **Problema**: Números hardcoded sem contexto
- **Solução**: Constantes nomeadas

```python
# Bad
if user.age > 18:

# Good
ADULT_AGE = 18
if user.age > ADULT_AGE:
```

### 3. Shotgun Surgery
- **Problema**: Mudança requer修改 em muitos lugares
- **Solução**:DRY, extrair abstração

### 4. Parallel Inheritance
- **Problema**: Hierarquias de classes paralelas
- **Solução**: Compor em vez de herdar

### 5. Primitive Obsession
- **Problema**: Usar primitivos para representar conceitos
- **Solução**: Value Objects

```python
# Bad
def create_user(name, email, phone):

# Good
def create_user(name: Name, email: Email, phone: Phone):
```

---

## Testing

### 1. Test Bloat
- **Problema**: Testes demais para coisas simples
- **Solução**: Testar comportamento, não implementação

### 2. Test Isolation Failure
- **Problema**: Testes dependem uns dos outros
- **Solução**: Cada teste é independente

### 3. Mock Overload
- **Problema**: Mocks demais, perdeu o significado
- **Solução**: Testar com dependências reais quando possível

---

## Evolução

| Data | Anti-Padrão | Solução Aplicada |
|------|-------------|------------------|
| 2026-05-30 | Initial version | Created with antigravity-cli skill |
