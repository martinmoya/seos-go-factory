# SEOS Go Factory Plugin

A SEOS plugin that acts as your autonomous Cloud & Backend Developer. It generates modern Go (Golang) code for microservices, CLI tools, and cloud infrastructure, writing it directly to your disk.

## 🚀 Features

- **Autonomous Execution:** Generates Go code based on your description and writes it directly to disk. No copy-pasting required.
- **Smart File Naming:** Automatically parses the generated code to find `func XXX` or `type XXX struct` and uses that name for the file (e.g., `server.go`).
- **Idiomatic Go:** Instructs the LLM to use standard Go conventions, including package declarations, explicit error handling (`if err != nil`), and comments.
- **Project Structure:** Automatically creates a `go_project/src/` directory in your active workspace to keep your Go modules organized.
- **Audit & Metrics:** Integrates natively with SEOS's `AuditService` and `MetricsService` to track file creation.

## 📦 Installation

Inside your SEOS console, run:

```text
/install https://github.com/martinmoya/seos-go-factory.git
```

## 💻 Usage

Use the `/go` command followed by a description of what you need.

### Syntax

```text
/go <description>
```

## 📝 Examples

### 1. Generate a CLI Tool

```text
/go A CLI tool that takes a URL as an argument and fetches the HTTP headers
```

**Result:** Creates `go_project/src/fetch_headers.go`.

### 2. Generate an API Server

```text
/go A REST API server using the standard net/http package with a /health endpoint
```

**Result:** Creates `go_project/src/api_server.go`.

## ⚙️ How It Works

1. The agent receives your command and constructs a prompt asking for modern Go code.
2. The LLM generates the code inside a Markdown block.
3. The agent extracts the code and uses a regular expression to find `func` or `struct` definitions.
4. It saves the file in `go_project/src/` with the `.go` extension.
5. SEOS logs the action to the immutable audit trail.

## 🔧 Requirements

- SEOS v3.0.0 or higher.
- An active LLM provider configured in SEOS (LM Studio, Ollama, OpenAI, etc.).
