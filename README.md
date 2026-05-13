# Gerenciador de Proteção Excel 🔒

Solução automatizada para gerenciamento de proteção de planilhas Excel utilizando a biblioteca `openpyxl`.

O projeto opera em dois modos estratégicos:

- Remoção de proteção de abas para edição operacional
- Replicação da estrutura de proteção original através do hash existente da senha

Ideal para workflows corporativos de manutenção, versionamento e atualização de arquivos `.xlsx`.

---

# 🚀 Funcionalidades

## 1. Desbloquear Planilha

Remove instantaneamente a proteção de todas as abas do arquivo Excel selecionado.

### Resultado

- Todas as células protegidas tornam-se editáveis
- Mantém fórmulas, estilos e estrutura original

### Exemplo

**Entrada**
```text
planilha_protegida.xlsx
```

**Saída**
```text
planilha_protegida_desbloqueado.xlsx
```

---

## 2. Clonar Proteção Original (Hash)

Replica as configurações de segurança de um arquivo original protegido para uma nova versão editada.

O processo copia:

- Hash da senha
- Configurações de bloqueio
- Estrutura de proteção das abas

Sem necessidade de conhecer a senha original.

### Cenário Corporativo

| Arquivo | Status |
|---|---|
| Planilha_Original.xlsx | Protegida |
| Planilha_Editada.xlsx | Editada / sem proteção |

### Resultado

```text
Planilha_Editada_bloqueado_hash.xlsx
```

A nova versão ficará protegida com a mesma estrutura da planilha original.

---

# 🛠️ Pré-requisitos

## Python

Necessário:

- Python 3.x

## Instalação da dependência

```bash
pip install openpyxl
```

---

# ▶️ Como Utilizar

## 1. Execute o script

```bash
python projeto.py
```

---

## 2. Escolha o modo de operação

### Opção 1 — Remover Proteção

```text
1
```

### Opção 2 — Clonar Proteção

```text
2
```

---

## 3. Informe os arquivos

Quando solicitado, informe o caminho completo:

```text
C:\Documentos\planilha.xlsx
```

### Dica

Você pode arrastar o arquivo diretamente para o terminal.

---

# 📂 Fluxos de Uso

## Fluxo 1 — Desbloquear Planilha

### Entrada

```text
planilha_protegida.xlsx
```

### Saída

```text
planilha_protegida_desbloqueado.xlsx
```

### Resultado

Todas as abas ficam liberadas para edição imediata.

---

## Fluxo 2 — Clonar Segurança

### Entrada

```text
Planilha_Original.xlsx
Planilha_Editada.xlsx
```

### Saída

```text
Planilha_Editada_bloqueado_hash.xlsx
```

### Resultado

A planilha editada herda exatamente a mesma proteção da original.

---

# ⚠️ Observações Importantes

## Formatos suportados

Compatível exclusivamente com:

```text
.xlsx
```

### Não recomendado

- `.xls`
- `.xlsm`

Arquivos com macros podem apresentar comportamento inconsistente dependendo da estrutura VBA.

---

## Escopo da proteção

O script atua apenas na proteção de interface do Excel:

- Bloqueio de células
- Proteção de abas
- Restrições de edição

### Não remove

- Senha de abertura do arquivo
- Criptografia AES do documento

---

## Política de segurança

O arquivo original nunca é sobrescrito.

O sistema sempre gera uma nova versão com sufixo automático:

```text
_desbloqueado
_bloqueado_hash
```

---

# 📌 Stack Tecnológica

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Motor de automação |
| openpyxl | Manipulação de arquivos Excel |
| Terminal/CLI | Execução operacional |

---

# 📈 Casos de Uso

- Atualização de templates corporativos protegidos
- Manutenção de relatórios bloqueados
- Versionamento de planilhas operacionais
- Migração de conteúdo preservando segurança
- Automação de workflows financeiros e administrativos

---