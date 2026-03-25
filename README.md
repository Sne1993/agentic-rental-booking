# 🏡 Agentic Rental Booking System
**Autonomous Multi‑Step Planning Agent with Human‑In‑The‑Loop Approval — Powered by FastAPI**

<div align="center">

https://img.shields.io/badge/Python-3.10+-blue.svg
https://img.shields.io/badge/FastAPI-0.115+-teal.svg
https://img.shields.io/badge/Agentic%20AI-Enabled-purple.svg
https://img.shields.io/badge/Status-Active-success.svg
https://img.shields.io/badge/License-MIT-green.svg

</div>

---

## ✨ Overview

This project implements a **fully autonomous, multi‑step Agentic AI system** for booking rental apartments.  
The agent performs sequential decision‑making, uses tool‑based actions, maintains state across steps, and requests **human approval before completing a booking**.

The core planning loop:

observe → plan → act → observe → approval → book → stop

Supports:
- ✅ Deterministic offline MockLLM
- ✅ Optional OpenAI Planner (tool-calling)
- ✅ Human‑in‑the‑loop approval
- ✅ FastAPI endpoints for full agent execution

---

## 🤖 Features

### ✅ Autonomous Agent Workflow
- Multi‑step staged reasoning
- Context passed across stages
- Supports both offline & LLM planners
- Clear tool boundaries

### ✅ Tool‑Based Actions
Agent uses tools to:
- 🔍 Search listings  
- 🧹 Filter listings  
- 💬 Message hosts  
- 📩 Pause for human approval  
- 🏷️ Book listings  
- 🛑 Stop when complete  

### ✅ Human Approval Flow
Before booking, the agent returns:

```json
{
  "status": "awaiting_human_approval",
  "listing_id": "APT‑001",
  "quoted_total": 380
}

