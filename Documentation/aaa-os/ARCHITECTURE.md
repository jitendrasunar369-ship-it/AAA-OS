# AAA OS: Agentic Linux Architecture

**Status:** Architecture proposal and implementation baseline  
**Repository role:** Linux kernel fork plus AAA OS integration work  
**Principle:** Keep the kernel small and dependable. Put AI, user experience, and agent orchestration in isolated user-space services.

## 1. Product goal

AAA OS is a bootable, installable Linux distribution with an AI-native desktop. A user should be able to express an intent, review a proposed plan, authorize the required actions, watch agents work, and inspect the result.

AAA OS is not a replacement kernel with an LLM embedded in it. Linux remains responsible for hardware, scheduling, memory, filesystems, networking, and process isolation. Agentic capabilities run in user space and communicate with the operating system through explicit, permission-controlled interfaces.

## 2. Proposed open-source foundation

| Layer | Initial choice | Responsibility |
|---|---|---|
| Kernel | Upstream Linux, maintained as an AAA OS fork | Hardware, drivers, scheduling, memory, filesystems, networking |
| Base distribution | Debian stable | Packages, security updates, reproducible distribution foundation |
| Bootable image | Debian live-build | Live USB and installer image pipeline |
| Init and services | systemd | Service lifecycle, logging, user sessions, resource limits |
| Desktop | Qt 6 / QML shell prototype; evaluate KDE Plasma integration | AAA desktop, launcher, agent workspace, notifications |
| Local model runtime | Ollama initially; llama.cpp as a lower-level alternative | Run supported local language models |
| Model gateway | LiteLLM | Common interface for local and remote model providers |
| Agent orchestration | LangGraph | Explicit stateful workflows, routing, retries, and human approval checkpoints |
| Tool protocol | Model Context Protocol (MCP) | Standardized connections to approved tools and services |
| System integration | D-Bus, xdg-desktop-portal, polkit | Narrow system APIs and user authorization |
| Isolation | bubblewrap and systemd sandboxing | Restrict agent tool execution and resource access |
| Agent state | SQLite initially | Local workflow state, settings, and audit metadata |
| Installer | Calamares | Graphical installation workflow |
| CI and tests | GitHub Actions, QEMU, pytest | Build, boot, and integration checks |

These are candidate components, not claims that they are already integrated. Versions and licenses must be checked and pinned before packaging.

## 3. System architecture

```text
+--------------------------------------------------------------+
|                         AAA Desktop                           |
|  Home | Agent Workspace | Apps | Files | Settings | Security  |
+-------------------------------+------------------------------+
                                |
                         AAA Desktop API
                                |
+-------------------------------v------------------------------+
|                    AAA Intelligence Services                  |
|  Intent Router | Planner | Agent Supervisor | Memory         |
|  Model Gateway | Workflow State | Result Verification        |
+-------------------------------+------------------------------+
                                |
                     Permissioned Tool Broker
                                |
+-------------------------------v------------------------------+
|                       Agent Workers                           |
| Research | Developer | Files | System Help | Automation      |
| Each worker receives only the tools and data it is granted.  |
+-------------------------------+------------------------------+
                                |
+-------------------------------v------------------------------+
|                    Secure Execution Boundary                  |
| MCP adapters | D-Bus APIs | Portals | bubblewrap | polkit     |
| Approval prompts | Resource limits | Audit events             |
+-------------------------------+------------------------------+
                                |
+-------------------------------v------------------------------+
|              Linux user space / system services               |
| systemd | NetworkManager | PipeWire | Package manager         |
+-------------------------------+------------------------------+
                                |
+-------------------------------v------------------------------+
|                    AAA Linux Kernel Fork                      |
| CPU | Memory | Processes | Drivers | Filesystems | Network    |
+-------------------------------+------------------------------+
                                |
                             Hardware
```

## 4. Agent roles

Agents are specialist workflows supervised by one coordinator. They are not independent root users.

- **Coordinator:** converts a request into a structured plan, chooses an agent, tracks state, and asks for approval when needed.
- **Research agent:** searches permitted sources, summarizes evidence, and records citations.
- **Developer agent:** works in a designated project workspace, runs tests, and presents diffs before changes are accepted.
- **File agent:** searches and organizes files only in user-granted locations.
- **System assistant:** explains system state and proposes settings changes; privileged changes require explicit authorization.
- **Automation agent:** runs user-approved workflows with bounded tools and visible logs.

A first release should implement the coordinator and one safe, read-only system-information agent before adding broad write access.

## 5. Safety and permission model

1. Agents run as an unprivileged user by default.
2. No agent receives unrestricted shell, root, or filesystem access.
3. Tools are allow-listed and expose narrow operations rather than arbitrary commands.
4. File access is limited to explicitly granted workspaces.
5. Network access is disabled by default for local tools unless a task grants it.
6. Destructive, privileged, financial, account, installation, and external-send actions require a clear user confirmation.
7. Every tool call records the requesting agent, tool, arguments summary, approval state, result, and timestamp.
8. Secrets and authentication tokens must not be written to prompts, logs, or ordinary workflow state.
9. Agent output is untrusted input; validate paths, arguments, and returned data before acting on them.
10. A user can stop an agent and revoke its session permissions.

## 6. Repository boundaries

This repository is a Linux kernel fork. Keep kernel-specific changes here:

- kernel configuration fragments and documented rationale;
- small, reviewable kernel patches only when a real kernel capability is required;
- build metadata and CI checks for kernel artifacts.

Keep the desktop, AI runtime, distribution packaging, and installer in a separate AAA OS integration repository or a clearly separated top-level integration tree. Do not place model runtimes, agent frameworks, UI dependencies, or large generated assets in the kernel tree.

Do not copy an entire kernel source tree into another repository. Pin upstream revisions and use reproducible fetch/build steps. Preserve Linux licensing, copyright notices, and all third-party notices.

## 7. Delivery roadmap

### Stage 0 — Foundation
- Confirm the kernel fork's upstream base and pin a known revision.
- Add a minimal AAA OS kernel config fragment.
- Build the kernel in CI and retain build logs and artifacts.
- Boot the resulting kernel in QEMU without passing through host disks.

### Stage 1 — Bootable Linux system
- Build a Debian-based live image with the AAA kernel.
- Add networking, audio, graphics, and basic diagnostics.
- Test BIOS/UEFI boot in QEMU.
- Add a repeatable installer and recovery path only after live boot is reliable.

### Stage 2 — Desktop prototype
- Build the AAA shell and launcher.
- Add Agent Workspace, system status, task history, and security/permissions views.
- Keep the shell usable when no AI model is installed or network is unavailable.

### Stage 3 — First AI service
- Integrate one local model runtime behind a model gateway.
- Implement the coordinator as a stateful workflow.
- Add a read-only system-information agent.
- Add visible progress, cancellation, and error reporting.

### Stage 4 — Secure multi-agent tools
- Add MCP adapters for carefully selected tools.
- Run tools in isolated, unprivileged workers.
- Add user approvals, scoped grants, and audit history.
- Add research, developer, and file agents one at a time with tests.

### Stage 5 — Product readiness
- Test upgrades, rollback, recovery, accessibility, and low-resource operation.
- Verify licenses and third-party notices.
- Publish reproducible image builds, checksums, and release notes.

## 8. First implementation milestone

The first milestone is **not** to add AI code to the kernel. It is to establish a reliable bootable base and a user-space service boundary.

Acceptance checks:
- Kernel builds from a pinned source revision in CI.
- Kernel boots in QEMU with serial logs available.
- The live image starts without touching host storage.
- The desktop can start with AI services disabled.
- The agent service runs unprivileged and exposes no arbitrary privileged command endpoint.
- A read-only agent can report system information and its tool calls are auditable.

## 9. Decision log

- **Kernel vs. AI:** AI stays in user space; kernel changes are made only for justified operating-system needs.
- **Local-first:** local inference is the default path; remote providers are optional and clearly identified.
- **Open-source first:** prefer auditable components with compatible licenses and active maintenance.
- **Incremental delivery:** every stage must build and test before the next layer is added.
- **Human control:** agent autonomy is bounded by explicit permissions and approvals.
