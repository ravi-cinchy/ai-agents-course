# 📡 JSON-RPC — Complete Study Notes

## 🧾 Overview

**JSON-RPC** (JavaScript Object Notation - Remote Procedure Call) is a lightweight protocol that allows a client to call methods (functions) on a remote server using JSON.

It focuses on **executing functions remotely**, rather than accessing resources like REST APIs.

---

## 🧠 Core Concept

Instead of interacting with URLs (like REST), JSON-RPC works by sending a request that specifies:

* a **method name**
* **parameters**
* an **ID** (to match responses)

The server executes the method and returns a result.

---

## 🔁 Basic Communication Flow

Client → JSON Request → Server
Server → Execute Method → JSON Response

---

## 📦 Request Structure

```json
{
  "jsonrpc": "2.0",
  "method": "subtract",
  "params": [10, 4],
  "id": 1
}
```

### 🔍 Fields Explained

* **jsonrpc**: Protocol version (always `"2.0"`)
* **method**: Name of the function to call
* **params**: Parameters for the method (optional)
* **id**: Unique identifier for the request (used in response)

---

## 📤 Response Structure

```json
{
  "jsonrpc": "2.0",
  "result": 6,
  "id": 1
}
```

### 🔍 Fields Explained

* **result**: Output of the method
* **id**: Matches the request ID

---

## ❌ Error Response

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32601,
    "message": "Method not found"
  },
  "id": 1
}
```

### 🔍 Error Fields

* **code**: Error code
* **message**: Description of the error

---

## 🔢 Parameter Types

### 1. Positional Parameters

```json
"params": [5, 3]
```

### 2. Named Parameters

```json
"params": {
  "a": 5,
  "b": 3
}
```

---

## 🔕 Notifications (No Response)

A request without an `id` is called a **notification**:

```json
{
  "jsonrpc": "2.0",
  "method": "logEvent",
  "params": ["user_logged_in"]
}
```

➡️ The server does **not** send a response.

---

## 📚 Batch Requests

Multiple requests can be sent together:

```json
[
  {
    "jsonrpc": "2.0",
    "method": "add",
    "params": [1, 2],
    "id": 1
  },
  {
    "jsonrpc": "2.0",
    "method": "subtract",
    "params": [5, 3],
    "id": 2
  }
]
```

---

## ⚖️ JSON-RPC vs REST

| Feature       | JSON-RPC            | REST                   |
| ------------- | ------------------- | ---------------------- |
| Focus         | Methods (functions) | Resources (URLs)       |
| Endpoint      | Single endpoint     | Multiple endpoints     |
| Request Style | Function call       | HTTP verbs (GET, POST) |
| Flexibility   | High                | Structured             |
| Caching       | Difficult           | Easier                 |

---

## ✅ Advantages

* Simple and lightweight
* Easy to implement
* Efficient for function-based APIs
* Supports batch operations
* Transport agnostic (HTTP, WebSocket, TCP)

---

## ❌ Disadvantages

* Less standardized than REST
* Harder to cache responses
* Less intuitive URLs (not human-readable)
* Limited built-in tooling compared to REST

---

## 🌍 Real-World Use Cases

* Blockchain APIs (e.g., Ethereum)
* Internal microservices
* Real-time systems using WebSockets
* High-performance backend communication

---

## 🧠 Quick Summary

JSON-RPC is a protocol for calling remote functions using JSON. A client sends a method name and parameters to a server, and the server responds with a result or an error.

---

## 🧪 Example Scenario

### Request:

```json
{
  "jsonrpc": "2.0",
  "method": "getBalance",
  "params": { "userId": 123 },
  "id": 10
}
```

### Response:

```json
{
  "jsonrpc": "2.0",
  "result": 2500,
  "id": 10
}
```

---

## 🔥 Pro Tip (For Agents)

JSON-RPC is great for **agent tool calling** because:

* it maps directly to function calls
* it’s structured and predictable
* easy for LLMs to generate and parse

---
