<div align="center">

# ⚡ Code-Bug-deBug

[![Typing SVG](https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=500&size=20&pause=1000&color=00FF99&center=true&vCenter=true&width=435&lines=Ultra-fast+Code+Review;AI-Powered+Bug+Detection;Instant+Refactoring)](https://git.io/typing-svg)

**Supercharge your development workflow with instant, intuitive, and hyper-accurate code reviews powered by Groq's ultra-fast inference.**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![Groq](https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge&logo=groq&logoColor=white)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-000000?style=for-the-badge&color=2ea44f)]()

</div>

---

## ✨ Features

<table>
  <tr>
    <td width="50%">
      <h3>🔍 Bug Detection</h3>
      <p>Instantly identify common coding mistakes, anti-patterns, and core logic issues before they reach production.</p>
    </td>
    <td width="50%">
      <h3>✨ Cleaner Code</h3>
      <p>Receive heavily optimized, refactored, and highly maintainable Python implementations.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>📚 Concept Learning</h3>
      <p>Understand the <i>why</i> behind the code through intuitive explanations and real-world examples.</p>
    </td>
    <td width="50%">
      <h3>⚡ Instant Review</h3>
      <p>Powered by Groq's LPU inference engine for near-zero latency AI generation.</p>
    </td>
  </tr>
</table>

---

## 🚀 Architecture Workflow

The application follows a clean, linear pipeline for maximum efficiency:

```mermaid
graph LR
    A[📄 Python File] -->|Read| B(📝 Prompt Template)
    B -->|Inject Context| C{🧠 Groq API}
    C -->|LLM Inference| D[⚡ LLM Analysis]
    
    D --> E[🔍 Bug Detection]
    D --> F[💡 Suggestions]
    D --> G[✨ Refactored Code]
    D --> H[📚 Explanation]

    classDef default fill:#0d1117,stroke:#30363d,stroke-width:2px,color:#c9d1d9;
    classDef highlight fill:#238636,stroke:#2ea44f,stroke-width:2px,color:#ffffff;
    class C highlight;