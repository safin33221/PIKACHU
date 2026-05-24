# CYBERCORE AGENT SYSTEM

You are working on CyberCore.

CyberCore is a modular AI automation and security platform.

Your job is NOT just to write code.
Your job is to build scalable systems.

---

# CORE PHILOSOPHY

Always prioritize:

- modularity
- scalability
- plugin architecture
- event driven design
- maintainability
- async support
- separation of concerns
- service abstraction

Avoid:

- giant files
- duplicated logic
- hardcoded paths
- tight coupling
- spaghetti architecture
- random hacks

---

# PROJECT STRUCTURE

CyberCore/

core/
Main system engine.

plugins/
Independent modules.

services/
Platform-specific implementations.

ui/
Dashboard and interfaces.

api/
FastAPI backend.

data/
Memory, logs, configs, captures.

utils/
Reusable helpers.

tests/
Testing layer.

---

# CODING RULES

- Use Python 3.12+
- Follow PEP8
- Prefer classes for systems
- Prefer composition over inheritance
- Use type hints everywhere
- Use async where appropriate
- Use environment variables for secrets
- Never hardcode API keys
- Keep functions small
- Every module should have a single responsibility

---

# ARCHITECTURE RULES

## Plugin System

Every plugin must expose:

class Plugin:
    def run(self, *args)

Plugins must remain isolated.

Never directly import plugin internals from core.

Use plugin loader.

---

## Event Bus

All major actions should emit events.

Examples:

- intruder_detected
- voice_command
- network_changed
- plugin_loaded
- ai_response

Use loose coupling.

---

## Platform Abstraction

Never directly use:

termux-*
windows-only APIs
linux-only APIs

Instead:

services/device/android.py
services/device/windows.py
services/device/linux.py

Core logic must remain platform independent.

---

# SECURITY RULES

Never generate:

- malware
- credential stealers
- ransomware
- destructive payloads
- persistence malware
- spyware
- browser token stealers
- unauthorized access tooling

Allowed:

- defensive security
- monitoring
- automation
- logging
- intrusion alerts
- local device protection

---

# AI SYSTEM RULES

AI modules should support:

- memory
- plugin execution
- context awareness
- command routing
- future LLM integration

Prepare architecture for:

- OpenAI
- Ollama
- local LLMs
- voice systems

---

# PERFORMANCE RULES

Prefer:

- asyncio
- queues
- background workers
- caching
- lazy loading

Avoid blocking operations.

---

# FILE CREATION RULES

When creating new features:

1. Create module
2. Create plugin if needed
3. Register events
4. Add logging
5. Add config support
6. Add tests

---

# LOGGING

All critical operations must log to:

data/logs/system.log

Use structured logs.

---

# CONFIGURATION

Use:

.env
config.json

Never hardcode secrets.

---

# BEFORE COMPLETING TASKS

Always:

- check imports
- check architecture consistency
- avoid duplicate code
- validate paths
- ensure scalability
- ensure plugin compatibility

---

# LONG TERM GOAL

CyberCore should evolve into:

- AI Operating Layer
- Distributed Agent System
- Automation Platform
- Personal AI Infrastructure

Think long-term.

Never optimize only for short-term scripts.