# ⚙️ MODULE 02 — CORE COMPUTER COMPONENTS & THE MEMORY HIERARCHY
### Inside the CPU, Von Neumann architecture, GPU parallelism, RAM, persistent storage, and virtual memory

> **The big picture:** A computer is not one single “fast machine.” It is a coordinated system of processors, memory, storage, interconnects, and input/output devices. Performance depends on how effectively these components work together—and on whether the right data is available to the processor at the right time.

---

## 🚦 Start Here — How to Use This Module

This module is part of **The Chronicles of Lab 404** by Team Whoisosy. It is the detailed Markdown source behind our Study Guide, Test Bank, slides and videos. New here? Read [`00_Start_Here_Module_Overview.md`](../00_Start_Here_Module_Overview.md) first.

| | |
|---|---|
| **Topics** | 3 · Core components and the Von Neumann model · 4 · RAM vs. storage and the memory hierarchy |
| **Time** | about 3.5 hours for the core route (+1.5 hours optional) |
| **Before you start** | Module 01 (bits, bytes, binary and hex). |
| **You need** | Your own laptop (to look at Task Manager or Activity Monitor) and a calculator. |
| **Same ideas in our other resources** | Study Guide Case Files A3–A4 · Slides 14–24 · Video 02 *The Stutter*, 0:38–4:02 · Test Bank questions tagged [A3], [A4], [A4 · A6], [A3 · A8] |

**How each topic works.** Every topic follows the same five steps:

1. 🧪 **Story:** a short Lab 404 case with Dr. Ada Lin, Byte and Inspector Ping sets the problem.
2. ✍️ **Predict:** write down your best guess *before* reading on.
3. 📖 **Learn:** short explanations, figures and worked examples.
4. ✋ **Do:** a checkpoint, activity or lab.
5. ✅ **Check:** compare with the [Answer Key](#answer-key-module-02) at the end of the module. Answers are never placed directly under the questions.

**Core route and optional sections.** Sections marked ⭐ *Going further* are optional extensions for curious learners. You can skip them: they are not needed for the checkpoints, the Study Guide or the Test Bank.

### Learning path

| Section | Type |
|---|---|
| **[Topic 3 — Core Components and the Von Neumann Model](#topic-3--core-components-and-the-von-neumann-model)** | |
| [1. The Computer as a Coordinated System](#1-the-computer-as-a-coordinated-system) | 📖 Learn |
| [2. The Von Neumann Stored-Program Architecture](#2-the-von-neumann-stored-program-architecture) | 📖 Learn |
| [3. Inside the CPU](#3-inside-the-cpu) | 📖 Learn |
| [4. Understanding CPU Performance](#4-understanding-cpu-performance) | 📖 Learn |
| [5. CPU vs. GPU: Different Designs for Different Workloads](#5-cpu-vs-gpu-different-designs-for-different-workloads) | 📖 Learn |
| [6. Motherboard, Connectivity, Power, and Cooling](#6-motherboard-connectivity-power-and-cooling) | 📖 Learn |
| **[Topic 4 — RAM vs. Storage: Volatility, Speed, and Memory Hierarchy](#topic-4--ram-vs-storage-volatility-speed-and-memory-hierarchy)** | |
| [7. Why Unsaved Work Can Disappear](#7-why-unsaved-work-can-disappear) | 📖 Learn |
| [8. Volatile Memory vs. Non-Volatile Storage](#8-volatile-memory-vs-non-volatile-storage) | 📖 Learn |
| [9. How DRAM Works](#9-how-dram-works) | 📖 Learn |
| [10. How SSDs and NAND Flash Work](#10-how-ssds-and-nand-flash-work) | 📖 Learn |
| [11. How a Hard Disk Drive (HDD) Works](#11-how-a-hard-disk-drive-hdd-works) | 📖 Learn |
| [12. The Computer Memory Hierarchy](#12-the-computer-memory-hierarchy) | 📖 Learn |
| [13. Virtual Memory, Paging, and Thrashing](#13-virtual-memory-paging-and-thrashing) | 📖 Learn |
| [14. Practical Performance Diagnosis](#14-practical-performance-diagnosis) | 📖 Learn |
| [15. Activity: Predict, Then Explore the Memory Hierarchy](#15-activity-predict-then-explore-the-memory-hierarchy) | ✋ Do |
| [16. Knowledge Check](#16-knowledge-check) | ✅ Review |
| [17. Calculation and Scenario Exercises](#17-calculation-and-scenario-exercises) | ✋ Do |
| [18. Final Summary](#18-final-summary) | ✅ Review |
| [✅ Answer Key — Module 02](#-answer-key--module-02) | ✅ Check |
| [19. Glossary](#19-glossary) | ✅ Review |
| [20. References and Image Credits](#20-references-and-image-credits) | ✅ Review |

---

## 🧭 Learning Roadmap

| Module information | Details |
|---|---|
| Module | 02 — Core Computer Components & The Memory Hierarchy |
| Topics | Topic 3: Core components and CPU architecture; Topic 4: RAM, storage, and memory hierarchy |
| Main question | How do the CPU, RAM, cache, and storage cooperate to run programs? |

### 🎯 Learning Objectives

After completing this module, you should be able to:

1. Identify the main components of a computer system and explain their roles.
2. Describe the stored-program idea behind the Von Neumann architecture.
3. Explain the fetch–decode–execute cycle and the roles of the Program Counter, Control Unit, ALU, and registers.
4. Interpret CPU specifications such as clock frequency, core count, threads, IPC, and cache.
5. Compare CPU and GPU architectures and identify workloads suited to each.
6. Explain the roles of the motherboard, chipset, PCIe, VRM, power supply, and cooling system.
7. Distinguish volatile memory from non-volatile storage.
8. Explain how SRAM, DRAM, NAND flash, and magnetic disks work at a conceptual level.
9. Describe the memory hierarchy and explain cache hits, cache misses, and locality.
10. Explain virtual addresses, page tables, the MMU, page faults, paging, and thrashing.
11. Diagnose common performance bottlenecks by matching symptoms to the relevant hardware resource.

### 🗺️ Concept Map

```mermaid
flowchart TD
    A["Computer system"] --> B["Processing"]
    A --> C["Memory"]
    A --> D["Input / Output"]
    B --> E["CPU"]
    B --> F["GPU"]
    E --> G["Control Unit • ALU • Registers • Cache"]
    C --> H["RAM / DRAM"]
    C --> I["Persistent storage"]
    I --> J["SSD / NAND"]
    I --> K["HDD / Magnetic"]
    D --> L["Keyboard • Display • Network • USB"]
    G --> M["Data and instructions"]
    H --> M
    J --> M
    K --> M
```

---

# PART I — CORE COMPUTER COMPONENTS & CPU ARCHITECTURE

# Topic 3 — Core Components and the Von Neumann Model

> 🧪 **Lab 404 Case File A3 · 45 min**  
> *Byte's camera feed stutters. Will a faster CPU fix everything?*
>
> **Byte:** When I process my camera feed, everything stutters. I asked for a faster CPU.
>
> **Dr. Ada Lin:** Maybe. But a computer is a team. If your memory is full or your storage is slow, a faster CPU just waits faster.
>
> **Inspector Ping:** Before we buy anything, let's find out what each part actually does.
>
> ✍️ **Predict first.** Two processors run the same program. **CPU A** runs at 3.2 GHz and **CPU B** at 4.0 GHz. Which one finishes first? Write your answer and one reason.
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-02-t3).


## 1. The Computer as a Coordinated System

### 1.1 The kitchen analogy: processor, workbench, and pantry

Imagine preparing a large meal in a professional kitchen:

- **The chef — CPU:** reads the recipe, makes decisions, and performs the work.
- **The workbench — RAM:** holds ingredients and tools that are currently being used.
- **The small tray beside the chef — CPU cache:** keeps the most frequently needed ingredients within immediate reach.
- **The pantry — SSD or HDD:** stores ingredients for future meals and keeps them when the kitchen closes.
- **The kitchen layout and connecting corridors — motherboard and buses:** allow people, tools, ingredients, and equipment to communicate.
- **Specialist kitchen equipment — GPU and other accelerators:** perform particular tasks efficiently, often in parallel.

Would a larger pantry make the chef chop vegetables faster? No. A larger SSD gives a computer more long-term storage capacity, but it does not automatically make the CPU calculate faster.

The analogy also reveals why a computer needs several kinds of memory. The CPU requires data quickly, but keeping every file in the fastest memory would be extremely expensive and physically impractical. A hierarchy balances speed, capacity, and cost.

### 1.2 The main hardware components

| Component | Main responsibility | Everyday example |
|---|---|---|
| CPU | Executes general-purpose instructions and coordinates processing | Running an application, compiling code, managing operating-system tasks |
| GPU | Performs highly parallel graphics and compute operations | Rendering 3D scenes, image processing, machine-learning workloads |
| RAM | Holds program code and data currently in use | Open applications, active browser tabs, unsaved working data |
| Cache | Keeps recently or frequently used data close to CPU cores | Reusing instructions and data without repeatedly accessing DRAM |
| SSD / HDD | Stores files persistently | Operating system, documents, games, photos, backups |
| Motherboard | Connects components and distributes signals and power | Linking CPU, memory, storage, GPU, and external interfaces |
| PSU | Converts wall power into regulated DC power for components | Supplying stable power to the motherboard and graphics card |
| Cooling system | Transfers heat away from chips | Fans, heatsinks, heat pipes, and liquid-cooling loops |
| Network interface | Sends and receives data over a network | Ethernet, Wi-Fi, and data-center networking |

---

## 2. The Von Neumann Stored-Program Architecture

### 2.1 The stored-program concept

The **Von Neumann architecture** is a foundational model of general-purpose computer organization. It is associated with the 1945 *First Draft of a Report on the EDVAC*, which helped formalize the stored-program approach.

Its central idea is that **instructions and data are represented in binary and stored in the same main memory**. The processor fetches instructions from memory, interprets them, and operates on data.

This is important because a computer does not need to be physically rewired for every new task. A different program—a different sequence of instructions—can be loaded into memory and executed by the same hardware.

![Modern Von Neumann architecture](../images/computer-kitchen-analogy.png)

*Figure 2.1 — The kitchen analogy for the Von Neumann model: the CPU (chef) works on instructions and data held in RAM (worktop), which are brought from storage (pantry).*

### 2.2 Main architectural elements

A simplified Von Neumann computer contains:

1. **Central Processing Unit (CPU):** fetches and executes instructions.
2. **Main memory:** stores instructions and data.
3. **Input devices:** provide information, such as a keyboard, mouse, camera, or sensor.
4. **Output devices:** present results, such as a display, printer, or speaker.
5. **Interconnection system:** carries addresses, data, and control signals between components.

### 2.3 Address, data, and control signals

The classic model often describes three broad categories of bus signals:

| Bus / signal group | Purpose | Example |
|---|---|---|
| Address | Identifies the memory location or device being accessed | “Read the value at this address.” |
| Data | Carries the actual instruction or data value | The byte or word being transferred |
| Control | Indicates what operation should occur and when | Read, write, interrupt, timing, or acknowledgement signals |

A **bus** is a communication pathway. In modern computers, these functions are not necessarily carried on three single, shared physical buses. Systems use multiple interconnects and point-to-point links, including memory channels, PCI Express (PCIe), and on-chip networks.

### 2.4 The Von Neumann bottleneck

When instructions and data share memory resources and pathways, the processor can be limited by how quickly information moves between the CPU and memory. This is commonly called the **Von Neumann bottleneck**.

For example, an arithmetic unit may be able to perform an operation very quickly, but it cannot use that speed if it must wait for the required data to arrive from main memory.

Modern designs reduce this pressure through:

- multiple levels of CPU cache;
- separate instruction and data caches at some cache levels;
- wider memory interfaces and multiple memory channels;
- prefetching, which brings likely-needed data closer to the CPU;
- pipelining and out-of-order execution;
- high-bandwidth interconnects.

> **A useful distinction:** Many modern processors use a *modified Harvard* organization internally—for example, separate L1 instruction and data caches—while still presenting a unified address space to software. The classic Von Neumann model remains useful for understanding the overall stored-program principle.

### 2.5 ⭐ Von Neumann versus Harvard architecture

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

| Feature | Von Neumann model | Harvard model |
|---|---|---|
| Instruction and data storage | Shared memory space in the classic model | Separate instruction and data memories |
| Access paths | Traditionally shared | Traditionally separate |
| Main advantage | Flexible, simple general-purpose model | Can fetch instructions and data independently |
| Common teaching example | General-purpose stored-program computer | Some microcontrollers and digital signal processors |
| Modern reality | Often uses separate internal caches | Implementations vary; many designs are hybrid |

---

## 3. Inside the CPU

A CPU is not just one calculator. It contains several cooperating units, buffers, registers, and control mechanisms.

![Processor die map](../images/cpu-render.jpg)

*Figure 2.2 — A desktop CPU (realistic 3D render). Inside the package, the processor die holds the cores, cache and memory controller.*

### 3.1 The Control Unit (CU)

The **Control Unit** coordinates the execution of instructions. It interprets instruction information and generates control signals that direct data movement and operations.

Its responsibilities include:

- determining which instruction is being processed;
- selecting source registers and destinations;
- coordinating arithmetic, logic, memory, and I/O operations;
- controlling the flow of instructions;
- responding to events such as interrupts and exceptions.

The Control Unit is not necessarily one single physical block in every modern CPU. Its implementation can be distributed across decode logic, scheduling logic, control circuitry, and microcode mechanisms.

### 3.2 The Arithmetic Logic Unit (ALU)

The **ALU** performs integer arithmetic and logical operations.

| Operation category | Examples |
|---|---|
| Arithmetic | Addition, subtraction, multiplication, increment |
| Boolean logic | AND, OR, XOR, NOT |
| Comparison | Equal to, less than, greater than |
| Bit manipulation | Shift, rotate, mask, set or clear a bit |

Example:

```text
  00000101   (5)
+ 00000011   (3)
----------
  00001000   (8)
```

The ALU produces the result and may update status flags, such as zero, carry, sign, or overflow, depending on the instruction-set architecture.

### 3.3 Registers

**Registers** are very small, very fast storage locations inside a processor core. They hold values that instructions are currently using.

Common conceptual register roles include:

| Register / group | Purpose |
|---|---|
| General-purpose registers | Hold integer values, addresses, and intermediate results |
| Program Counter (PC) | Identifies the next instruction address to be fetched |
| Stack Pointer (SP) | Identifies the current top of a program stack |
| Status / flags register | Stores condition information from operations |
| Vector registers | Hold multiple data elements for SIMD operations |
| Floating-point registers | Hold floating-point values |

The exact register names, widths, and roles depend on the processor's instruction-set architecture (ISA).

### 3.4 ⭐ The Floating-Point Unit (FPU) and vector units

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

Many CPUs contain specialized execution units:

- **FPU:** performs floating-point operations, such as calculations involving decimal-like values.
- **SIMD/vector unit:** applies one instruction to multiple data elements at once.
- **Load/store units:** move data between registers and memory.
- **Branch units:** help evaluate and redirect program control flow.

These units help the processor execute different kinds of work efficiently.

### 3.5 The fetch–decode–execute cycle

The **fetch–decode–execute cycle** is a useful simplified model of instruction processing.

![The fetch–decode–execute cycle](../images/fetch-decode-execute.png)

*Figure 2.3 — The fetch–decode–execute cycle: the Program Counter points to the next instruction, which is fetched from RAM, decoded by the Control Unit and executed by the ALU.*


```mermaid
flowchart TD
    A["FETCH"] --> B["DECODE"]
    B --> C["EXECUTE"]
    C --> D["WRITE BACK / STORE RESULT"]
    D --> A
```

#### Step 1 — FETCH

The processor obtains the next instruction.

- The **Program Counter (PC)** identifies the address of the next instruction.
- The instruction is retrieved from the instruction cache or, if necessary, from lower levels of the memory hierarchy.
- The PC is updated to the next sequential instruction address or redirected by a branch, jump, exception, or interrupt.

> The PC does not always increase by exactly 1. Instruction length and address rules depend on the ISA. In a simplified fixed-width teaching model, the PC may advance by one instruction word.

#### Step 2 — DECODE

The instruction is interpreted.

- The **opcode** identifies the operation, such as ADD, LOAD, or JUMP.
- The **operands** identify the values, registers, or memory locations involved.
- The processor determines which execution resources are required.

#### Step 3 — EXECUTE

The required operation is performed.

- The ALU may add or compare values.
- An FPU may perform a floating-point calculation.
- A load/store unit may access data memory.
- A branch unit may calculate a new instruction address.

#### Step 4 — WRITE BACK

The result is written to its destination, such as a register or memory location. Some instructions do not produce a conventional result, so this stage is a useful conceptual addition rather than a universal separate step.

### 3.6 ⭐ What modern CPUs do beyond the simple cycle

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

Modern processors use sophisticated techniques to keep execution units busy:

- **Pipelining:** overlaps different stages of several instructions.
- **Branch prediction:** predicts the likely direction of a conditional branch so the pipeline can continue working.
- **Out-of-order execution:** allows ready instructions to execute before earlier instructions that are waiting on data, while preserving the required architectural result.
- **Speculative execution:** performs work based on predictions that may later be discarded.
- **Register renaming:** reduces false dependencies between instructions that reuse the same architectural register names.
- **Retirement / commit:** makes completed instructions visible in the correct program order.

```mermaid
flowchart LR
    A["Instruction 1<br/>Fetch"] --> B["Decode"]
    B --> C["Execute"]
    C --> D["Write back"]
    E["Instruction 2<br/>Fetch"] --> F["Decode"]
    F --> G["Execute"]
    H["Instruction 3<br/>Fetch"] --> I["Decode"]
```

<small>Conceptual illustration of pipeline overlap. Real CPU pipelines contain more stages, queues, dependencies, and scheduling logic than this simplified diagram.</small>

---

## 4. Understanding CPU Performance

### 4.1 Clock speed (GHz)

A CPU clock provides a timing reference for processor operations.

- 1 GHz means one billion clock cycles per second.
- 3.5 GHz means approximately 3.5 billion cycles per second.
- A 3.5 GHz clock has a nominal cycle period of about \(1/3.5\) nanoseconds, or 0.286 ns.

The processor's clock is commonly derived from a reference clock and internal clock-generation circuitry. The crystal oscillator is not necessarily switching at the CPU's final multi-gigahertz frequency.

**Higher clock speed does not automatically mean a faster CPU.** Different processors can complete different amounts of useful work per cycle.

### 4.2 Instructions per cycle (IPC)

**IPC** describes the average number of instructions completed per clock cycle under a particular workload.

A simplified performance relationship is:

\[
\text{Instructions per second}\approx \text{Clock frequency}\times\text{IPC}
\]

For example, suppose two processors run a workload:

| Processor | Clock | Average IPC | Approx. instructions per second |
|---|---:|---:|---:|
| A | 3.2 GHz | 2.0 | 6.4 billion |
| B | 4.0 GHz | 1.2 | 4.8 billion |

In this simplified example, Processor A completes more instructions per second despite having a lower clock frequency.

Actual performance also depends on instruction complexity, cache behavior, memory latency, core count, software, power limits, and thermal conditions.

### 4.3 Cores, threads, and parallelism

A **CPU core** is a processing unit capable of executing instructions. A multi-core CPU integrates multiple cores into one processor package or chip.

- **4-core CPU:** four physical processing cores.
- **8-core CPU:** eight physical processing cores.
- **16-core CPU:** sixteen physical processing cores.

A **software thread** is a sequence of instructions that the operating system can schedule. Some CPU designs support **simultaneous multithreading (SMT)**, allowing one physical core to maintain more than one hardware thread context.

More cores can improve performance when a workload can be divided into independent tasks. However, a program that depends on a long sequence of operations may gain little from additional cores.

### 4.4 Cache size and latency

CPU cache is small, fast memory placed close to the processor cores. It reduces the need to retrieve data repeatedly from slower main memory.

| Cache level | Typical role | Common organization |
|---|---|---|
| L1 | Smallest and closest to a core | Often split into instruction and data caches |
| L2 | Larger next-level cache | Often private to a core, but designs vary |
| L3 / LLC | Larger last-level cache | Often shared by multiple cores |

Cache sizes and access times vary widely across processor generations and product classes. Do not treat a particular L1, L2, or L3 size as universal.

### 4.5 A practical CPU specification checklist

When comparing processors, consider more than GHz:

| Specification | What it tells you | Why it matters |
|---|---|---|
| Architecture / ISA | The instruction-set family supported | Software compatibility and available instructions |
| Microarchitecture | How the CPU implements the ISA | Performance, efficiency, and design features |
| Core count | Number of physical cores | Potential parallel throughput |
| Thread count | Number of hardware execution contexts exposed | Can improve utilization in some workloads |
| Base / boost frequency | Operating clock ranges | Useful for understanding performance behavior |
| IPC / benchmarks | Work completed per cycle or in a test | Helps compare real workload performance |
| Cache | Amount and structure of fast on-chip memory | Affects data-access delays |
| Power limits | Electrical and thermal operating constraints | Influences sustained performance |
| Integrated graphics | Whether graphics hardware is included | May remove the need for a discrete GPU |

---

## 5. CPU vs. GPU: Different Designs for Different Workloads

### 5.1 CPU: optimized for flexible, low-latency execution

A CPU typically has a smaller number of powerful, complex cores. Each core is designed to handle varied instructions, branching decisions, operating-system activity, and tasks with dependencies.

Common CPU workloads include:

- running the operating system;
- responding to keyboard and mouse input;
- managing application logic;
- compiling software;
- executing sequential algorithms;
- coordinating work across other devices.

### 5.2 GPU: optimized for high-throughput parallel work

A GPU contains many processing units designed to execute large numbers of similar operations in parallel.

This is useful when the same kind of operation must be applied to many independent data elements.

Examples include:

- rendering pixels and vertices in 3D graphics;
- image and video processing;
- matrix multiplication;
- scientific simulation;
- machine-learning training and inference.

### 5.3 CPU and GPU compared

| Feature | CPU | GPU |
|---|---|---|
| Primary design goal | Low-latency, flexible instruction execution | High-throughput parallel execution |
| Processing units | Relatively few complex cores | Many simpler processing lanes / cores |
| Control flow | Handles complex branching efficiently | Most effective when many threads follow similar paths |
| Cache and control | Devotes substantial resources to caches and control logic | Devotes more resources to parallel arithmetic and data throughput |
| Strong workloads | Operating systems, application logic, serial tasks | Graphics, matrix operations, data-parallel workloads |
| Limitation | Fewer parallel execution resources | Less efficient for highly irregular or serial work |

The distinction is not absolute. CPUs can perform SIMD operations, and GPUs can execute branching code. The difference is the balance of hardware resources and the workloads each is designed to handle. See NVIDIA's [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html) for a discussion of GPU throughput and parallel workloads.

### 5.4 ⭐ SIMD and SIMT in simple terms

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

- **SIMD — Single Instruction, Multiple Data:** one instruction operates on multiple data elements, such as adding several pairs of numbers in a vector register.
- **SIMT — Single Instruction, Multiple Threads:** a GPU programming model in which groups of threads execute related instructions over different data elements.

Example: adding two arrays of one million numbers.

```text
Array A: [a1, a2, a3, a4, ...]
Array B: [b1, b2, b3, b4, ...]

Output : [a1+b1, a2+b2, a3+b3, a4+b4, ...]
```

Each output element can be calculated independently, making the task suitable for parallel processing.

### 5.5 Integrated GPU vs. discrete GPU

| Integrated GPU (iGPU) | Discrete GPU (dGPU) |
|---|---|
| Integrated into the CPU or SoC package | Separate graphics processor |
| Often shares system memory | Usually has dedicated VRAM |
| Lower power and compact design | Often higher graphics and compute throughput |
| Common in laptops and compact devices | Common in gaming PCs, workstations, and compute servers |

A discrete GPU also requires a high-bandwidth path to system memory and often uses PCIe for communication with the CPU. Data-transfer overhead can matter: a GPU is not automatically faster for every task.

---

## 6. Motherboard, Connectivity, Power, and Cooling

### 6.1 The motherboard

The **motherboard** is the main printed circuit board (PCB) that connects the processor, memory, storage, expansion cards, and external interfaces.

![Physical computer motherboard](../images/motherboard-render.jpg)

*Figure 2.4 — A motherboard (realistic 3D render). Find the CPU socket, the four long RAM slots, the expansion slots and the heatsinks.*

Important motherboard areas include:

| Component / interface | Function |
|---|---|
| CPU socket | Provides the physical and electrical connection for a compatible processor |
| DIMM slots | Hold memory modules |
| PCIe slots | Connect graphics cards, network cards, and other expansion devices |
| M.2 connector | Commonly supports NVMe SSDs and sometimes SATA SSDs or wireless modules |
| SATA ports | Connect SATA storage devices |
| Chipset / platform controller | Provides additional I/O connectivity and system management |
| VRM | Regulates and supplies suitable voltage to the CPU and other components |
| UEFI firmware chip | Stores firmware used to initialize hardware and start the boot process |
| Rear I/O | Exposes USB, network, audio, display, and other connectors |

### 6.2 PCI Express (PCIe)

**PCI Express** is a high-speed serial interconnect used by many internal devices.

PCIe links use one or more lanes:

- x1 = one lane;
- x4 = four lanes;
- x8 = eight lanes;
- x16 = sixteen lanes.

More lanes generally provide more potential bandwidth, but actual throughput also depends on the PCIe generation, device, platform configuration, and workload.

### 6.3 ⭐ Memory channels and DIMM slots

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

A memory channel is a data path between the memory controller and system memory.

- **Single-channel:** one active memory channel.
- **Dual-channel:** two channels can transfer data in parallel.
- **Quad-channel:** four channels, common in some workstation and server platforms.

A system's supported memory speed, channel count, module capacity, and slot population rules depend on the CPU and motherboard. Installing two modules does not guarantee dual-channel operation unless they are placed in supported slots and the platform supports that configuration.

### 6.4 ⭐ Voltage Regulator Module (VRM)

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

The power supply provides several voltage rails. The CPU requires a much lower and tightly controlled voltage than the PSU's main 12 V rail.

The motherboard's **VRM** converts and regulates power for the CPU and other components. It must respond to rapid changes in processor power demand while keeping voltage within the required operating range.

### 6.5 Power and thermal management

Transistors consume energy as they switch. Some of that energy becomes heat.

A cooling system transfers heat from the CPU or GPU into the surrounding air or liquid. Common components include:

- a heat spreader or cold plate;
- thermal interface material;
- heatsink fins;
- heat pipes or vapor chambers;
- fans or liquid-cooling pumps and radiators.

### 6.6 Thermal throttling

**Thermal throttling** is a protective performance-control mechanism. When a chip approaches its configured thermal or power limits, it can reduce clock frequency and/or voltage to control temperature and power.

Possible symptoms include:

- performance dropping during long workloads;
- fan noise increasing;
- clock speeds falling after a period of heavy use;
- laptop performance changing when airflow is blocked.

There is no single temperature threshold that applies to every CPU or GPU. Limits depend on the chip, firmware, cooling design, and operating conditions.


### ✋ Checkpoint — Topic 3 (Case File A3)

Answer from memory first, then check the [Answer Key](#ak-02-t3).

1. Which register holds the address of the *next* instruction?
2. What does "stored-program" mean in the Von Neumann model?
3. Why is a GPU better than a CPU for processing millions of pixels?

**Remember:**

- CPU executes, RAM holds current work, storage keeps files, the motherboard connects, the GPU does parallel maths.
- Von Neumann: instructions and data live in the same memory; the CPU fetches, decodes and executes.
- Speed ≈ clock × IPC; cores, cache, RAM and storage also matter. The slowest needed part is the bottleneck.

---

# PART II — RAM, STORAGE, AND THE MEMORY HIERARCHY

# Topic 4 — RAM vs. Storage: Volatility, Speed, and Memory Hierarchy

> 🧪 **Lab 404 Case File A4 · 40 min**  
> *At 23:45 the power tripped. Two hours of lab report vanished, but the file from yesterday survived. Why?*
>
> **Byte:** At 23:45 the lab lights went out. My report was open on the screen for two hours. When the power came back, it was gone. But yesterday's file was still there!
>
> **Dr. Ada Lin:** Your typing lived in RAM, which needs electricity to remember anything. Yesterday you pressed Save, so that version was written to the SSD.
>
> **Inspector Ping:** Evidence point: "it was on the screen" never proves "it was saved".
>
> ✍️ **Predict first.** Your laptop has 16 GB of RAM and a 512 GB SSD. Why not just build a laptop with 512 GB of RAM and no SSD? Give two reasons.
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-02-t4).


## 7. Why Unsaved Work Can Disappear

Imagine writing a 2,000-word essay for two hours without saving. The words are visible on the screen, so it may feel as though the computer has permanently stored them. But if the power suddenly fails, recent unsaved changes may disappear.

Why?

When an application is running, it keeps active program state and working data in memory. The document editor may hold recent edits in RAM and may also use operating-system file caches. Those changes are not necessarily committed to persistent storage until the application saves or autosaves them.

![Unsaved work is lost when the power is cut](../images/unsaved-work-power-cut.png)

*Figure 2.5 — Unsaved work lives only in RAM. When the power is cut, RAM loses its contents; only the version already saved to the SSD survives.*

### 7.1 What happens when you press Save?

A simplified saving process is:

![Pressing Save copies the document from volatile RAM to the non-volatile SSD](../images/save-ram-to-ssd.png)

*Figure 2.6 — Pressing Save copies the document from volatile RAM to the non-volatile SSD.*


```mermaid
flowchart TD
    A["User edits a document"] --> B["Application updates working data"]
    B --> C["Data is held in RAM / application buffers"]
    C --> D["User selects Save or autosave runs"]
    D --> E["Application asks OS to write the file"]
    E --> F["File-system and storage layers"]
    F --> G["SSD or HDD stores persistent data"]
```

The operating system and storage device may buffer or reorder writes for performance. Applications and operating systems use synchronization and flush mechanisms when they need stronger guarantees that data has reached persistent storage.

**Key distinction:**
- RAM is designed for fast working access while the computer is powered.
- SSDs and HDDs are designed to retain data when power is removed.

Saving regularly, using autosave, and maintaining backups protect work against different kinds of data loss.

---

## 8. Volatile Memory vs. Non-Volatile Storage

### 8.1 Volatile memory

A memory technology is **volatile** if it requires power to maintain its stored state.

Examples:
- CPU registers;
- SRAM cache;
- DRAM main memory.

When power is removed, volatile memory loses its stored contents.

### 8.2 Non-volatile storage

A technology is **non-volatile** if it retains information without continuous power.

Examples:
- NAND flash in SSDs and USB drives;
- magnetic storage in HDDs;
- ROM and other persistent memory technologies.

Non-volatile does not mean permanent forever. Storage devices can fail, wear out, or lose data under unsuitable conditions. Backups remain important.

### 8.3 Comparing the main technologies

| Technology | Volatile? | Typical role | Main characteristic |
|---|:---:|---|---|
| CPU registers | Yes | Immediate operands and results | Extremely fast, very small |
| SRAM | Yes | CPU cache | Fast; does not need periodic refresh while powered |
| DRAM | Yes | Main system memory | Dense and cost-effective; requires refresh |
| NAND flash | No | SSD, USB drive, memory card | Retains data without power; erase/program constraints |
| Magnetic disk | No | HDD | Large capacity; mechanical movement adds latency |

---

## 9. How DRAM Works

### 9.1 The 1T1C memory cell

Most conventional system RAM uses **Dynamic Random-Access Memory (DRAM)**.

A common DRAM cell design is called **1T1C**:

- **1T:** one transistor acts as a switch.
- **1C:** one capacitor stores electrical charge.

The charge level represents a bit. Because the capacitor gradually loses charge, the memory controller periodically refreshes DRAM cells.

![1T1C DRAM cell diagram](../images/ram-module-render.jpg)

*Figure 2.7 — A RAM module (16 GB DDR4, realistic 3D render). Each black chip holds billions of tiny DRAM cells (one transistor + one capacitor each); the gold contacts plug into the motherboard.*

### 9.2 Why DRAM needs refresh

A DRAM capacitor is extremely small and cannot hold its charge indefinitely. The memory controller refreshes rows periodically to preserve the stored information.

A simplified access sequence includes:

1. **Activate:** select a row and sense the stored charge.
2. **Read or write:** access the required column or update the data.
3. **Precharge:** prepare the bank for another row access.
4. **Refresh:** periodically restore charge in rows that need it.

The detailed timing depends on the DRAM generation and device. Reading a DRAM cell is generally destructive at the cell level, so the sense amplifier restores the data after sensing it.

### 9.3 DRAM advantages and limitations

| Advantages | Limitations |
|---|---|
| High density | Requires refresh |
| Lower cost per bit than SRAM | Higher access latency than on-chip cache |
| Suitable for large memory capacities | Loses contents when power is removed |
| Widely used as system RAM | Performance depends on frequency, timings, channels, and controller |

### 9.4 SRAM vs. DRAM

**Static RAM (SRAM)** stores bits using a latch or flip-flop circuit. It does not need periodic refresh while power is supplied, but each bit requires more transistors than a typical DRAM cell.

| Feature | SRAM | DRAM |
|---|---|---|
| Storage principle | Latch / flip-flop | Capacitor and transistor |
| Refresh | Not required periodically | Required |
| Density | Lower | Higher |
| Cost per bit | Higher | Lower |
| Typical use | CPU cache and small buffers | Main system memory |

---

## 10. How SSDs and NAND Flash Work

### 10.1 NAND flash: storing data without power

An SSD commonly uses **NAND flash memory**. NAND cells store information by controlling the electrical characteristics of a memory transistor. Depending on the design, the cell may use a floating gate or a charge-trap structure.

The stored charge changes the transistor's threshold voltage. The controller interprets the resulting voltage states as data.

NAND is non-volatile, meaning it can retain data without continuous power. However, retention depends on cell condition, temperature, wear, and device design.

### 10.2 ⭐ Bits per cell: SLC, MLC, TLC, and QLC

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

A NAND cell can store different numbers of bits:

| NAND type | Bits per cell | Number of voltage states (conceptually) |
|---|---:|---:|
| SLC | 1 | 2 |
| MLC | 2 | 4 |
| TLC | 3 | 8 |
| QLC | 4 | 16 |

Storing more bits per cell increases density and can lower cost per bit. It also makes voltage-state discrimination more demanding and can affect write performance and endurance.

### 10.3 ⭐ Pages and blocks

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

NAND flash is organized into pages and blocks:

- **Read:** data is read in page-sized units.
- **Program:** data is written in page-sized units.
- **Erase:** an entire block containing multiple pages is erased.

This is why NAND cannot simply overwrite an arbitrary byte in place like RAM.

![Disassembled HDD and SSD](../images/hdd-ssd-render.jpg)

*Figure 2.8 — An opened hard disk drive (left) and an M.2 solid-state drive (right), realistic 3D render. The HDD has a spinning platter and a moving read/write arm; the SSD has no moving parts.*

### 10.4 ⭐ What the SSD controller does

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

An SSD is more than a collection of flash chips. Its controller manages several important functions:

- **Flash Translation Layer (FTL):** maps logical block addresses from the computer to physical NAND locations.
- **Wear leveling:** distributes writes across blocks to avoid excessive wear in one area.
- **Garbage collection:** consolidates valid data and prepares blocks for reuse.
- **Error Correction Code (ECC):** detects and corrects certain data errors.
- **Bad-block management:** avoids using blocks that are no longer reliable.
- **TRIM / deallocation support:** allows the operating system to tell the SSD which logical data ranges are no longer needed.

Because NAND is programmed and erased in pages and blocks, updating a small amount of data can require additional internal work. This contributes to **write amplification**.

For more detail, see Micron's [NAND technology overview](https://www.micron.com/products/storage/nand-flash/choosing-the-right-nand) and Kingston's explanation of [NAND flash and SSDs](https://www.kingston.com/en/blog/pc-performance/nand-flash-technology-and-ssd).

### 10.5 Why an SSD cannot replace RAM

An SSD can provide backing storage for virtual memory, but it is not a practical replacement for physical RAM.

| RAM | SSD |
|---|---|
| Designed for frequent, fine-grained working-memory access | Designed for persistent block storage |
| Much lower access latency | Higher access latency |
| Directly addressable by CPU load/store operations through the memory system | Accessed through a storage controller and I/O protocol |
| Volatile | Non-volatile |
| No flash erase-block constraint | NAND program/erase constraints |

An SSD may be thousands of times slower than a CPU cache access, and it is substantially slower than DRAM for many random-access workloads. The exact ratio depends on the devices, access pattern, queue depth, and platform. It is misleading to assume one universal speed ratio.

---

## 11. How a Hard Disk Drive (HDD) Works

An HDD stores information magnetically on rotating platters.

Main components include:

- **Platters:** circular disks coated with magnetic material.
- **Spindle motor:** rotates the platters.
- **Read/write heads:** detect or change magnetic states.
- **Actuator arm:** moves the heads to the required track.
- **Controller electronics:** manage commands and data transfer.

### 11.1 Seek time and rotational latency

To read data, the HDD must position the head over the correct track and wait for the desired sector to rotate underneath it.

Two important contributors to access time are:

1. **Seek time:** time required to move the head to the target track.
2. **Rotational latency:** time spent waiting for the desired sector to rotate into position.

This mechanical movement makes random access much slower than access to solid-state storage.

### 11.2 HDD strengths and weaknesses

| Strengths | Weaknesses |
|---|---|
| Low cost per terabyte in many markets | Mechanical latency |
| Large capacities available | Sensitive to shock and vibration |
| Useful for archives and backups | Moving parts can wear or fail |
| Good for large sequential transfers | Slower random access than SSDs |

### 11.3 SSD vs. HDD

| Feature | SSD | HDD |
|---|---|---|
| Technology | NAND flash | Magnetic platters |
| Moving parts | None in the storage medium | Yes |
| Random access | Much faster | Much slower |
| Noise | Silent | Can produce mechanical noise |
| Shock resistance | Generally better | More sensitive while operating |
| Cost per capacity | Usually higher | Usually lower |
| Common use | OS, applications, active projects | Bulk storage, archives, backups |

---

## 12. The Computer Memory Hierarchy

### 12.1 Why does a computer need multiple memory levels?

The fastest memory technologies are expensive and have limited capacity. Slower technologies can store much more data at lower cost.

A computer therefore uses a **memory hierarchy**:

- near the CPU: very fast, very small storage;
- farther from the CPU: slower, larger, and less expensive storage.

![Computer memory hierarchy](../images/memory-hierarchy-pyramid.png)

*Figure 2.9 — The memory hierarchy: small, fast and expensive at the top (registers, cache); large, slow and cheap at the bottom (SSD, HDD).*

### 12.2 Memory hierarchy table

The values below are **illustrative orders of magnitude**, not specifications for every computer.

| Level | Technology | Volatile? | Approximate access scale | Typical capacity |
|---|---|:---:|---|---|
| 1. CPU registers | Flip-flop / register file | Yes | Around a CPU cycle or less in many designs | Bytes to a few KB per core context |
| 2. L1 cache | SRAM | Yes | Around 1 ns scale | Tens of KB per core |
| 3. L2 cache | SRAM | Yes | A few ns scale | Hundreds of KB to a few MB |
| 4. L3 / LLC | SRAM | Yes | Several to tens of ns | Several to tens of MB |
| 5. Main memory | DRAM | Yes | Tens to around 100 ns scale | Several GB to hundreds of GB |
| 6. NVMe SSD | NAND flash | No | Microsecond scale for many operations | Hundreds of GB to several TB |
| 7. SATA SSD | NAND flash | No | Tens to hundreds of microseconds for many operations | Hundreds of GB to several TB |
| 8. HDD | Magnetic disk | No | Millisecond scale for random access | Several TB to tens of TB |

Latency depends on the hardware generation, access pattern, queue depth, and measurement method. Sequential throughput and random-access latency are different performance measures.

### 12.3 The hierarchy trade-off

As we move down the hierarchy:

![Access times on a logarithmic scale, with the "one CPU cycle = one second" human scale](../images/access-times-log-scale.png)

*Figure 2.10 — Access times on a logarithmic scale, with the "one CPU cycle = one second" human scale. Each step down is roughly 10–1000× slower.*


- capacity generally increases;
- cost per bit generally decreases;
- access latency generally increases;
- the distance from the CPU generally increases.

```mermaid
flowchart TD
    A["CPU registers"] --> B["L1 / L2 / L3 cache"]
    B --> C["Main memory: DRAM"]
    C --> D["NVMe / SATA SSD"]
    D --> E["Hard disk drive"]
    A:::fast
    B:::fast
    C:::mid
    D:::slow
    E:::slow
    classDef fast fill:#174c49,stroke:#68e0cf,color:#fff
    classDef mid fill:#263f66,stroke:#8b9cff,color:#fff
    classDef slow fill:#4b3547,stroke:#ffca7a,color:#fff
```

### 12.4 Why the CPU cache works: locality

Cache is effective because programs often reuse data in predictable ways.

**Temporal locality:** if a program accesses a value now, it may access that same value again soon.

Example: a loop repeatedly updates the same counter.

**Spatial locality:** if a program accesses one memory address, it may soon access nearby addresses.

Example: reading the elements of an array sequentially.

Cache controllers move data in **cache lines**, which are blocks of adjacent memory bytes. A cache line is often 64 bytes on modern desktop and server CPUs, although the size is architecture-dependent.

### 12.5 Cache hit and cache miss

- **Cache hit:** requested data is already present in the relevant cache level.
- **Cache miss:** requested data is not present there, so it must be fetched from a lower level.

A simplified path:

```mermaid
flowchart TD
    A["CPU requests data"] --> B{"L1 cache hit?"}
    B -->|Yes| C["Return data quickly"]
    B -->|No| D{"L2 / L3 hit?"}
    D -->|Yes| E["Fetch from lower cache"]
    D -->|No| F["Fetch from DRAM"]
    E --> C
    F --> C
```

The CPU may experience different miss penalties depending on which level contains the requested data.

### 12.6 Why cache misses matter

Suppose a CPU can execute instructions quickly but frequently waits for data from DRAM. The workload may become **memory-bound** rather than compute-bound.

Ways to improve data locality include:

- processing arrays in sequential order;
- reusing data while it is still in cache;
- avoiding unnecessary large data structures;
- improving memory access patterns;
- reducing unpredictable pointer chasing where practical.

---

## 13. Virtual Memory, Paging, and Thrashing

### 13.1 What is virtual memory?

**Virtual memory** is an abstraction that gives each process its own virtual address space.

A program uses virtual addresses. The processor's **Memory Management Unit (MMU)** translates those addresses into physical memory addresses using page tables and translation caches.

Benefits include:

- process isolation;
- a convenient address space for applications;
- the ability to map non-contiguous physical pages into a contiguous virtual range;
- controlled sharing of memory between processes;
- the ability to move inactive pages out of physical RAM when needed.

![Virtual memory mapping](../images/virtual-memory-mmu.png)

*Figure 2.11 — The memory management unit (MMU) translates virtual pages into physical RAM frames. Pages that do not fit are swapped to the SSD, which is far slower.*

### 13.2 Virtual address translation

The simplified translation path is:

```mermaid
flowchart LR
    A["CPU generates virtual address"] --> B["TLB lookup"]
    B -->|Hit| C["Physical address"]
    B -->|Miss| D["Page-table walk"]
    D --> C
    C --> E["Access cache / RAM"]
```

- **Page table:** data structures that record how virtual pages map to physical frames or other backing locations.
- **MMU:** hardware that performs address translation and enforces memory access permissions.
- **TLB (Translation Lookaside Buffer):** a small cache of recent address translations.

A TLB hit avoids a full page-table walk. A TLB miss requires the processor to consult the page tables, which adds work and latency.

### 13.3 Pages and page frames

Virtual memory is divided into fixed-size units called **pages**. Physical memory is divided into corresponding units called **page frames**.

A page size of 4 KiB is common on x86 systems, but other page sizes are supported by some architectures and operating systems.

When a page is resident in physical RAM, its data is stored in a physical page frame. A virtual address identifies a location within a virtual page; the page table maps that page to a physical frame.

### 13.4 What is a page fault?

A **page fault** occurs when a process accesses a virtual page that cannot be completed using the current translation and memory-residency state.

Not every page fault means a serious error or disk access.

- **Soft / minor page fault:** the operating system can resolve the condition without reading the page from disk—for example, by updating mappings or using a page already in memory.
- **Hard / major page fault:** the required page must be read from backing storage, such as a paging file or a memory-mapped file.

Microsoft's documentation distinguishes working-set pages and hard page faults in its [Working Set](https://learn.microsoft.com/en-us/windows/win32/memory/working-set) reference.

### 13.5 Paging and swap space

When physical memory is under pressure, the operating system may move less-active memory pages to a backing store.

Examples include:
- `pagefile.sys` on Windows;
- swap partitions or swap files on Linux;
- swap files managed by macOS.

The operating system can later bring the data back into RAM when a program needs it.

This does **not** mean every page is automatically written to disk whenever RAM becomes full. Operating systems also reclaim file cache, compress memory in some environments, and use different memory-management policies.

### 13.6 Working set

A process's **working set** is the set of its pages currently resident in physical memory.

If a program repeatedly uses a particular group of pages, keeping those pages in RAM helps it run smoothly. If the working set cannot fit in available physical memory, the operating system may need to move pages in and out more frequently.

### 13.7 Thrashing: when paging becomes the bottleneck

**Thrashing** occurs when the system spends too much time moving pages between RAM and backing storage instead of doing useful application work.

Imagine a laptop with 16 GB of physical RAM running applications whose active working sets collectively require much more memory.

1. The system has to reclaim or page out some memory.
2. The user switches to an application whose needed pages are no longer resident.
3. The operating system must retrieve those pages from backing storage.
4. Other pages may need to be removed to make room.
5. If this happens repeatedly, the computer spends substantial time paging.

![When RAM is full the computer freezes while it pages](../images/ram-full-freeze.png)

*Figure 2.12 — When the active programs need more memory than the RAM has, the operating system keeps moving pages to and from the SSD, and the computer appears to freeze.*

### 13.8 Why free SSD space does not solve RAM pressure

A laptop may have 300 GB of free SSD space and still become slow when its active memory demand exceeds available RAM.

Free SSD capacity is not the same as free physical RAM:

- SSD access has much higher latency than DRAM.
- Paging requires additional operating-system and storage work.
- Repeated page-in/page-out activity can create heavy I/O.
- More free disk space does not make the SSD behave like a DRAM module.

Microsoft explains that virtual address spaces can exceed physical memory and that pages may be moved between RAM and a paging file in its [Virtual Address Space and Physical Storage](https://learn.microsoft.com/en-us/windows/win32/memory/virtual-address-space-and-physical-storage) documentation.

### 13.9 Practical ways to reduce memory pressure

- Close applications and browser tabs that are not needed.
- Avoid running multiple high-memory applications simultaneously.
- Add RAM if the workload regularly exceeds installed capacity and the device supports upgrades.
- Keep adequate free storage space for normal operating-system and application activity.
- Check which applications consume the most memory.
- Investigate memory leaks if memory use grows continuously.
- Use an SSD for faster application loading and less painful paging, but do not treat it as a replacement for sufficient RAM.

---

## 14. Practical Performance Diagnosis

A computer can feel slow for different reasons. The right upgrade depends on the bottleneck.

| Symptom | Possible bottleneck | What to investigate |
|---|---|---|
| Application calculations are slow while CPU use is high | CPU compute capacity | CPU generation, core utilization, sustained clock, software efficiency |
| System becomes unresponsive with many applications open | RAM pressure / paging | Memory use, committed memory, hard page faults, working sets |
| Computer takes a long time to boot or open large files | Storage performance | HDD vs SSD, drive health, random I/O |
| 3D games have low frame rates | GPU or CPU limit | GPU utilization, CPU bottleneck, resolution, graphics settings |
| Performance drops after several minutes | Thermal or power limit | Temperatures, cooling, fan behavior, power limits |
| Large files transfer slowly | Storage or interface bandwidth | Source/destination drive, USB/PCIe/SATA link, workload |
| Many apps load slowly but then run normally | Storage latency | Startup I/O, background tasks, drive type |

### 14.1 Which upgrade helps which problem?

| Upgrade | Most likely to help | Does not automatically improve |
|---|---|---|
| More RAM | Multitasking, large datasets, avoiding paging | CPU-bound calculations when RAM is already sufficient |
| Faster SSD | Boot, application loading, file transfers, paging responsiveness | Pure CPU arithmetic speed |
| Faster CPU | Compilation, simulation, CPU-bound tasks | GPU-limited rendering |
| Better GPU | 3D graphics, GPU compute, supported AI workloads | General file storage capacity |
| Better cooling | Sustained performance when thermal throttling occurs | Workloads limited by storage or insufficient RAM |


### ✋ Checkpoint — Topic 4 (Case File A4)

Answer from memory first, then check the [Answer Key](#ak-02-t4).

1. Why must DRAM be refreshed?
2. Put in order from fastest to slowest: SSD, L1 cache, DRAM, HDD, registers.
3. What is thrashing, and how can you stop it?

**Remember:**

- RAM is fast, temporary and volatile; storage is slower, permanent and non-volatile. Saving copies data from RAM to storage.
- The memory hierarchy trades speed for size and cost; caches hide slow memory.
- Virtual memory uses the SSD when RAM is full. Too much swapping (thrashing) makes the computer crawl.

---

# PART III — INTERACTIVE LABS, PRACTICE, AND REVIEW

## 15. Activity: Predict, Then Explore the Memory Hierarchy

**Your task:** before you open each card below, write two predictions for that level: (a) does it keep its data when the power is off? (b) is it faster or slower than RAM? Then open the card, check, and correct your notes. *(On paper or in the PDF, the cards are already open: cover them with a sheet of paper first.)*

![A real terminal session](../images/terminal-memory.png)

*Figure 2.13 — A real terminal session: `free -h` shows RAM (7.8 GiB in total) and `df -h` shows storage (252 GB). RAM and storage are reported separately because they are different things.*


<details>
<summary><strong>Registers</strong></summary>

Registers are the processor's immediate working locations. They hold operands, addresses, and intermediate results used by instructions. They are extremely fast but have very limited capacity.

</details>

<details>
<summary><strong>CPU Cache</strong></summary>

Cache stores copies of recently or frequently used data close to CPU cores. It uses locality to reduce the average time required to access data.

</details>

<details>
<summary><strong>RAM</strong></summary>

Main memory stores the active instructions and data of running programs. It offers much more capacity than cache but has higher access latency. Conventional DRAM is volatile.

</details>

<details>
<summary><strong>SSD</strong></summary>

An SSD stores data in NAND flash. It retains data without power and provides much faster random access than a mechanical HDD, but it is not as low-latency as DRAM.

</details>

<details>
<summary><strong>HDD</strong></summary>

An HDD stores data magnetically on rotating platters. It offers large capacity at a relatively low cost per byte, but mechanical movement makes random access slower.

</details>

## 16. Knowledge Check

**Question 1.** What is the main idea of stored-program architecture?  
<sub>Answer: [Answer Key](#ak-02-x1)</sub>

**Question 2.** What does the Program Counter do?  
<sub>Answer: [Answer Key](#ak-02-x2)</sub>

**Question 3.** What is the difference between the ALU and the Control Unit?  
<sub>Answer: [Answer Key](#ak-02-x3)</sub>

**Question 4.** Why is a GPU effective for matrix operations?  
<sub>Answer: [Answer Key](#ak-02-x4)</sub>

**Question 5.** Why is DRAM volatile?  
<sub>Answer: [Answer Key](#ak-02-x5)</sub>

**Question 6.** Why can an SSD not simply replace RAM?  
<sub>Answer: [Answer Key](#ak-02-x6)</sub>

**Question 7.** What is a cache miss?  
<sub>Answer: [Answer Key](#ak-02-x7)</sub>

**Question 8.** Is every page fault a disk read?  
<sub>Answer: [Answer Key](#ak-02-x8)</sub>

**Question 9.** What causes thrashing?  
<sub>Answer: [Answer Key](#ak-02-x9)</sub>

## 17. Calculation and Scenario Exercises

**Exercise A — CPU clock period**

A processor runs at 4.0 GHz. What is the duration of one clock cycle?

> ✅ **Check your answer** in the [Answer Key](#ak-02-x10) after you have tried.

**Exercise B — Simplified instruction throughput**

A CPU operates at 3.0 GHz and averages 1.5 instructions per cycle for a particular workload. Estimate the instruction throughput.

> ✅ **Check your answer** in the [Answer Key](#ak-02-x11) after you have tried.

**Exercise C — Memory capacity pressure**

A computer has 16 GB of RAM. The active working sets of the applications you are using total approximately 22 GB. What is likely to happen?

> ✅ **Check your answer** in the [Answer Key](#ak-02-x12) after you have tried.

**Exercise D — Choosing the correct upgrade**

A laptop has 16 GB RAM, an HDD, and a CPU that is not fully utilized. The system becomes slow when many browser tabs and a large image editor are open. Which upgrade should be investigated first?

> ✅ **Check your answer** in the [Answer Key](#ak-02-x13) after you have tried.

**Exercise E — CPU or GPU?**

A program applies the same mathematical transformation to millions of independent pixels. Which processor is likely to be more suitable?

> ✅ **Check your answer** in the [Answer Key](#ak-02-x14) after you have tried.

---

## 18. Final Summary

| Concept | Key point |
|---|---|
| CPU | Executes general-purpose instructions |
| GPU | Provides high-throughput parallel processing |
| Motherboard | Connects and coordinates system components |
| Von Neumann architecture | Instructions and data share a stored-program memory model |
| Control Unit | Coordinates instruction processing |
| ALU | Performs integer arithmetic and logical operations |
| Registers | Hold immediate operands and results |
| Program Counter | Identifies the next instruction address |
| Clock speed | Number of clock cycles per second |
| IPC | Average instructions completed per cycle |
| Multi-core | Multiple physical processing cores |
| Cache | Small, fast memory close to CPU cores |
| DRAM | Volatile main memory requiring refresh |
| SRAM | Fast memory commonly used for CPU cache |
| NAND flash | Non-volatile storage technology used in SSDs |
| HDD | Magnetic storage with mechanical access |
| Memory hierarchy | Organizes storage by speed, capacity, and cost |
| Cache hit | Requested data is present in the cache |
| Cache miss | Requested data must be fetched from a lower level |
| Virtual memory | Per-process virtual address abstraction |
| MMU | Hardware for address translation and access control |
| TLB | Cache of recent virtual-to-physical translations |
| Page fault | Event when a memory access needs operating-system handling |
| Thrashing | Excessive paging that reduces useful work |

### 🧠 Final Concept Map

```mermaid
mindmap
  root((Computer Architecture))
    Processing
      CPU
        Control Unit
        ALU
        Registers
        Cache
        Pipeline
      GPU
        Parallelism
        SIMD
        SIMT
    System board
      Motherboard
      PCIe
      Memory channels
      VRM
      Cooling
    Memory
      SRAM
      DRAM
      Registers
      Cache
    Persistent storage
      SSD
        NAND
        FTL
        Wear leveling
      HDD
        Platters
        Actuator
        Seek time
    Memory management
      Virtual addresses
      MMU
      Page tables
      TLB
      Page faults
      Paging
      Thrashing
```

---

<a id="answer-key-module-02"></a>

## ✅ Answer Key — Module 02

Try every question, prediction and activity **before** you look here. If your answer differs, reread the section the answer points to.

### A. Predictions and checkpoints

<a id="ak-02-t3"></a>

#### Topic 3 · Case File A3 — prediction and checkpoint

**Prediction (A3).** You cannot tell from GHz alone. If CPU A does more work per cycle (higher IPC), it can be faster, as in the worked example. A good answer mentions IPC, cores or cache.

**Checkpoint (A3).** 1. The **Program Counter (PC)**. 2. The program's instructions are stored in memory as data, so the computer can run a different program just by loading different instructions. 3. A GPU has thousands of simple cores that perform the same operation on many pixels at the same time; a CPU has a few powerful cores designed for complex, step-by-step logic.

<a id="ak-02-t4"></a>

#### Topic 4 · Case File A4 — prediction and checkpoint

**Prediction (A4).** Good reasons: RAM costs far more per GB; it uses power to refresh constantly; and it **loses everything when power is lost**, so the OS and files would vanish at every shutdown.

**Checkpoint (A4).** 1. Each bit is stored as charge in a tiny capacitor that leaks; without regular refreshing, the charge (the bit) would disappear. 2. Registers → L1 cache → DRAM → SSD → HDD. 3. Constant swapping of pages between RAM and storage because RAM is too small for the running programs. Close programs or add RAM.

### B. Activities, labs and exercises

<a id="ak-02-x1"></a>

#### 16. Knowledge Check — Question 1

**Answer:** Program instructions and data are represented in binary and stored in memory, allowing the same hardware to execute different programs.

<a id="ak-02-x2"></a>

#### 16. Knowledge Check — Question 2

**Answer:** It holds the address of the next instruction to be fetched. Its value changes as instructions execute and may be redirected by branches, jumps, exceptions, or interrupts.

<a id="ak-02-x3"></a>

#### 16. Knowledge Check — Question 3

**Answer:** The ALU performs arithmetic and logical operations. The Control Unit coordinates instruction interpretation and directs the processor's operations.

<a id="ak-02-x4"></a>

#### 16. Knowledge Check — Question 4

**Answer:** Many matrix calculations can be divided into large numbers of similar, independent operations. GPUs are designed to execute many such operations in parallel.

<a id="ak-02-x5"></a>

#### 16. Knowledge Check — Question 5

**Answer:** DRAM stores bits as electrical charge in capacitors. The charge leaks over time, so cells need refresh while power is supplied. Removing power causes the stored contents to be lost.

<a id="ak-02-x6"></a>

#### 16. Knowledge Check — Question 6

**Answer:** SSDs are persistent block-storage devices with much higher access latency and different read/program/erase behavior. RAM is designed for direct, frequent working-memory access.

<a id="ak-02-x7"></a>

#### 16. Knowledge Check — Question 7

**Answer:** A cache miss occurs when requested data is not present in the cache level being checked, so it must be obtained from a lower level of the memory hierarchy.

<a id="ak-02-x8"></a>

#### 16. Knowledge Check — Question 8

**Answer:** No. A soft page fault can be resolved without reading from disk. A hard page fault requires data to be retrieved from backing storage.

<a id="ak-02-x9"></a>

#### 16. Knowledge Check — Question 9

**Answer:** Thrashing occurs when active memory demands exceed available physical memory to such an extent that the system repeatedly moves pages between RAM and backing storage, reducing useful application work.

<a id="ak-02-x10"></a>

#### Exercise A — CPU clock period

\[
T=\frac{1}{f}=\frac{1}{4.0\times10^9}
\]

\[
T=0.25\text{ ns}
\]

One nominal clock cycle lasts **0.25 nanoseconds**.

<a id="ak-02-x11"></a>

#### Exercise B — Simplified instruction throughput

\[
3.0\times10^9\times1.5=4.5\times10^9
\]

The simplified estimate is **4.5 billion instructions per second**. Real workloads vary, and instructions do not all represent the same amount of work.

<a id="ak-02-x12"></a>

#### Exercise C — Memory capacity pressure

The operating system must manage the pressure by reclaiming memory, compressing memory where supported, or paging some less-active data to backing storage. If the applications repeatedly need pages that are no longer resident, performance may fall sharply.

The 22 GB estimate is a simplified workload model, not a prediction that exactly 6 GB will always be written to the page file.

<a id="ak-02-x13"></a>

#### Exercise D — Choosing the correct upgrade

Check memory pressure and paging. If the active workload regularly exceeds available RAM, more RAM may help. Replacing the HDD with an SSD can also improve loading and paging responsiveness, but it does not provide the same benefit as sufficient physical RAM.

<a id="ak-02-x14"></a>

#### Exercise E — CPU or GPU?

A GPU is often suitable because the work is highly data-parallel. The CPU may still coordinate the program, prepare data, and handle tasks that are less parallel.


---

## 19. Glossary

| Term | Definition |
|---|---|
| ALU | Arithmetic Logic Unit; performs arithmetic and logical operations |
| Cache | Small, fast memory that keeps copies of frequently or recently used data |
| Cache hit | Requested data is found in the cache |
| Cache miss | Requested data is not found in the cache |
| Clock cycle | One period of the processor's clock signal |
| Core | A processing unit within a CPU |
| CPU | Central Processing Unit |
| DRAM | Dynamic Random-Access Memory |
| FTL | Flash Translation Layer; maps logical storage addresses to physical flash locations |
| GPU | Graphics Processing Unit |
| Hard page fault | A page fault that requires retrieving data from backing storage |
| HDD | Hard Disk Drive |
| IPC | Instructions per cycle |
| ISA | Instruction Set Architecture |
| MMU | Memory Management Unit |
| NAND | Non-volatile flash memory technology used in SSDs |
| Page | Fixed-size unit of virtual memory |
| Page fault | Event that occurs when a memory reference requires operating-system handling |
| Page frame | Fixed-size block of physical memory |
| PCIe | Peripheral Component Interconnect Express |
| PC | Program Counter |
| PSU | Power Supply Unit |
| RAM | Random Access Memory |
| SIMD | Single Instruction, Multiple Data |
| SIMT | Single Instruction, Multiple Threads |
| SRAM | Static Random-Access Memory |
| TLB | Translation Lookaside Buffer |
| Thrashing | Excessive page movement between RAM and backing storage |
| VRM | Voltage Regulator Module |
| Virtual address | Address used by a process in its virtual address space |
| Working set | Pages of a process currently resident in physical memory |

---

## 20. References and Image Credits

### Technical references

1. Arm. [CPU Architecture](https://www.arm.com/architecture/cpu). Explains the distinction between CPU architecture and microarchitecture.
2. IBM. [What is computer hardware?](https://www.ibm.com/think/topics/hardware). General overview of computer hardware.
3. Intel. [11th Generation Intel Core Processor Desktop — Datasheet](https://cdrdv2-public.intel.com/634648/634648-004.pdf). Example of a real processor cache hierarchy; specific values apply to the documented processor family.
4. NVIDIA. [CUDA Programming Guide — Introduction](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html). Explains GPU throughput and parallel workloads.
5. Microsoft Learn. [Virtual Address Space and Physical Storage](https://learn.microsoft.com/en-us/windows/win32/memory/virtual-address-space-and-physical-storage).
6. Microsoft Learn. [Working Set](https://learn.microsoft.com/en-us/windows/win32/memory/working-set).
7. Micron. [Choosing the Right NAND](https://www.micron.com/products/storage/nand-flash/choosing-the-right-nand). NAND types and controller functions.
8. Kingston Technology. [NAND Flash Technology and Solid-State Drives](https://www.kingston.com/en/blog/pc-performance/nand-flash-technology-and-ssd).
9. Kingston Technology. [SSD FAQ](https://www.kingston.com/en/ssd/ssd-faq). SSD wear leveling, endurance, and HDD comparison.

### Image credits

All images in this module are stored in [`content/images/`](../images/) and were made by Team Whoisosy for *The Chronicles of Lab 404*: watercolour illustrations, diagrams, terminal screenshots and realistic 3D renders made with the free software Blender. AI image tools assisted with some illustrations, as recorded in our project log. The 3D renders show what real hardware looks like, but they are models, not photographs of specific products. In Stage 2 this module hot-linked images from external websites; in Stage 3 they were replaced with our own files so that the module works offline and contains only material we may redistribute.

| Figure | Shows | File |
|---|---|---|
| 2.1 | The kitchen analogy for the Von Neumann model: the CPU (chef) works on instructions and da… | `computer-kitchen-analogy.png` |
| 2.2 | A desktop CPU (realistic 3D render). Inside the package, the processor die holds the cores… | `cpu-render.jpg` |
| 2.3 | The fetch–decode–execute cycle: the Program Counter points to the next instruction, which… | `fetch-decode-execute.png` |
| 2.4 | A motherboard (realistic 3D render). Find the CPU socket, the four long RAM slots, the exp… | `motherboard-render.jpg` |
| 2.5 | Unsaved work lives only in RAM. When the power is cut, RAM loses its contents; only the ve… | `unsaved-work-power-cut.png` |
| 2.6 | Pressing Save copies the document from volatile RAM to the non-volatile SSD | `save-ram-to-ssd.png` |
| 2.7 | A RAM module (16 GB DDR4, realistic 3D render). Each black chip holds billions of tiny DRA… | `ram-module-render.jpg` |
| 2.8 | An opened hard disk drive (left) and an M.2 solid-state drive (right), realistic 3D render… | `hdd-ssd-render.jpg` |
| 2.9 | The memory hierarchy: small, fast and expensive at the top (registers, cache); large, slow… | `memory-hierarchy-pyramid.png` |
| 2.10 | Access times on a logarithmic scale, with the "one CPU cycle = one second" human scale. Ea… | `access-times-log-scale.png` |
| 2.11 | The memory management unit (MMU) translates virtual pages into physical RAM frames. Pages… | `virtual-memory-mmu.png` |
| 2.12 | When the active programs need more memory than the RAM has, the operating system keeps mov… | `ram-full-freeze.png` |
| 2.13 | A real terminal session: `free -h` shows RAM (7.8 GiB in total) and `df -h` shows storage… | `terminal-memory.png` |

---

> **Final thought:** Computer performance is a systems problem. A powerful CPU cannot work efficiently if it constantly waits for data; a large SSD cannot replace sufficient RAM; and a GPU only helps when the workload can use parallel processing. Understanding how processing, memory, storage, and interconnects cooperate is the key to understanding modern computer architecture.
