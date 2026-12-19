---
layout: default
title: "Week 3: Python"
has_toc: true
nav_order: 4
---

<style>
  p {
    text-align: justify;
  }
</style>

# Week 3: Introduction to Python

[![Offered by FS/ISE](https://img.shields.io/badge/Offered%20by-FS%2FISE-blue)](https://fs-ise.github.io/handbook/)
![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green.svg)

In the two Python sessions, we will start to program in Python and explore the CoLRev Python package.
You do not have to bring prior experience with Python, but we assume that you are familiar with an object-orient programming language (like Java or C).

In the Python sessions, you might find the material either very straightforward or in need of more explanation and examples for practice.
We have prepared for both scenarios: for those who finish early, there are optional 'Challenge' tasks included in the notebooks.
These aren't mandatory but can help you start thinking about your upcoming project work.
If you have any questions during or after the sessions, we're here to assist. We've also provided additional resources for further practice.

{: .objective }
> In the two sessions, our goals are to
> 
> - Familiarize with the Python syntax
> - Understand how to use other Python modules and libraries
> - Prepare for extending the functionality of the CoLRev package

{: .text-center }

```mermaid

graph TD
    A["<b>Goal:</b> From Python basics to a CoLRev plugin-ready package"] --> S1["<b>Python Session 1:</b><br/>Data items<br>External libraries<br>Functions"];
    S1 --> S2["<b>Python Session 2:</b><br/>Object-oriented code<br>CoLRev infrastructure<br>Save & commit"];
    S2 --> S3["<b>Python Session 3:</b><br/>Creating a package<br>CoLRev plugin context"];
    S3 --> R["<b>Result:</b> Tested package + CoLRev plugin foundations"];

    style A fill:#a2a2e2,stroke:#000,stroke-width:1px,color:#000
    style S1 fill:#f2d08b,stroke:#000,stroke-width:1px,color:#000
    style S2 fill:#f2d08b,stroke:#000,stroke-width:1px,color:#000
    style S3 fill:#f2d08b,stroke:#000,stroke-width:1px,color:#000
    style R fill:#d199f1,stroke:#000,stroke-width:1px,color:#000

```

After you have used CoLRev in the last notebook, it is instructive to create a project and run through the operations to understand how CoLRev works.
To do this, we recommend starting a Codespace from the fork of your group.
You will also need to create a separate project directory in the Codespace (as explained in the notebooks).
Try to run the operations presented in the [asciinema recording](https://colrev-environment.github.io/colrev/){: target="_blank"} in the CoLRev documentation and analyze how the data in the project (Git) repository changes.

{: .deliverable }
![tasks logo](../assets/iconmonstr-clipboard-5.svg)Contribute code to a fork, create branches and merge code ([deadline](../index.html#deliverables)).