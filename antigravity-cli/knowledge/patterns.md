# Padrões Identificados

Registro de padrões recorrentes identificados pela skill antigravity-cli.

---

## Padrões de Arquitetura

### 1. Layered Architecture
- **Quando**: Aplicações web tradicionais
- **Aplicação**: UI → Business Logic → Data Access
- **Benefício**: Separação clara de responsabilidades

### 2. Hexagonal Architecture (Ports & Adapters)
- **Quando**: Sistemas com múltiplas integrações
- **Aplicação**: Core → Ports → Adapters
- **Benefício**: Testabilidade, flexibilidade

### 3. Event-Driven Architecture
- **Quando**: Sistemas reativos, alta concorrência
- **Aplicação**: Events → Event Bus → Handlers
- **Benefício**: Baixo acoplamento, escalabilidade

### 4. CQRS (Command Query Responsibility Segregation)
- **Quando**: Sistemas com чита/write asymmetry
- **Aplicação**: Commands → Write Model; Queries → Read Model
- **Benefício**: Performance, clareza

---

## Padrões de Código

### 1. Repository Pattern
```python
class UserRepository:
    def get(self, id): ...
    def save(self, user): ...
    def delete(self, id): ...
```

### 2. Factory Pattern
```python
def create_payment_gateway(provider):
    if provider == 'stripe':
        return StripeGateway()
    elif provider == 'paypal':
        return PayPalGateway()
```

### 3. Strategy Pattern
```python
class Authenticator:
    def __init__(self, strategy):
        self.strategy = strategy

    def authenticate(self, credentials):
        return self.strategy.authenticate(credentials)
```

### 4. Observer Pattern
```javascript
class EventEmitter {
    on(event, callback) { ... }
    emit(event, data) { ... }
}
```

---

## Padrões de Debugging

### 1. Binary Search Debugging
- Dividir o problema ao meio
- Testar qual metade contém o bug
- Repetir até isolar

### 2. Rubber Duck Debugging
- Explicar o problema em voz alta
- O ato de explicar revela suposições erradas

### 3. Scientific Method Debugging
- Formular hipótese
- Predizer resultado
- Testar
- Analisar resultado
- Repetir

---

## Padrões de Testing

### 1. Arrange-Act-Assert
```python
def test_user_creation():
    # Arrange
    repo = UserRepository()

    # Act
    user = repo.create(name="John")

    # Assert
    assert user.name == "John"
```

### 2. Given-When-Then
```gherkin
Given user is logged in
When user clicks delete
Then confirmation dialog appears
```

### 3. Test Data Builders
```python
class UserBuilder:
    def with_name(self, name):
        self.name = name
        return self

    def build(self):
        return User(name=self.name)
```

---

## Evolução

| Data | Padrão | Contexto |
|------|--------|----------|
| 2026-05-30 | Initial version | Created with antigravity-cli skill |
