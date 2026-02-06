# Vehicle Configuration System

## Project Overview
The Vehicle Configuration System is a console-based Python application that allows users to configure vehicles based on their preferred transmission type and fuel technology.  
The system dynamically generates and displays detailed vehicle specifications using Object-Oriented Programming (OOP) principles.

This project represents a simplified, real-world automobile configuration workflow with proper input validation, modular design, and clear output formatting.

---

## Objectives
<ul>
  <li>Apply Python OOP principles in a practical use case</li>
  <li>Design a menu-driven vehicle configuration system</li>
  <li>Implement input validation and error handling</li>
  <li>Organize code using modular programming practices</li>
</ul>

---

## Key Features
<ul>
  <li>Supports multiple vehicle variants:
    <ul>
      <li>Manual Gasoline</li>
      <li>Automatic Gasoline</li>
      <li>Automatic Electric</li>
      <li>Hybrid (Gasoline + Electric)</li>
    </ul>
  </li>
  <li>Simple and user-friendly console interaction</li>
  <li>Input validation to prevent invalid configurations</li>
  <li>Structured and readable display of vehicle specifications</li>
  <li>Modular and maintainable code structure</li>
</ul>

---

## Concepts and Skills Demonstrated
<ul>
  <li>Object-Oriented Programming (OOP)
    <ul>
      <li>Inheritance</li>
      <li>Polymorphism</li>
      <li>Encapsulation</li>
    </ul>
  </li>
  <li>Modular programming</li>
  <li>Input validation and exception handling</li>
  <li>Console-based application development</li>
  <li>Basic performance measurement using <code>timeit</code></li>
</ul>

---

## Technologies Used
<ul>
  <li>Python 3.x</li>
</ul>

---

## Supported Vehicle Variants

<table>
  <tr>
    <th>Model</th>
    <th>Transmission</th>
    <th>Fuel Type</th>
  </tr>
  <tr>
    <td>M01</td>
    <td>Manual</td>
    <td>Gasoline</td>
  </tr>
  <tr>
    <td>M02</td>
    <td>Automatic</td>
    <td>Gasoline</td>
  </tr>
  <tr>
    <td>M03</td>
    <td>Automatic</td>
    <td>Electric</td>
  </tr>
  <tr>
    <td>M04</td>
    <td>Automatic</td>
    <td>Hybrid</td>
  </tr>
</table>

<p>
Each variant displays key specifications such as engine or motor details, mileage, safety features, and comfort features.
</p>

---

## Project Structure

<pre>
Vehicle-Configuration-System/
│
├── src/
│   ├── main.py                # User interaction and program flow
│   ├── model_classes.py       # Car base class and vehicle variants
│   └── validation.py          # Input validation logic
│
├── docs/
│   ├── Design_Document.pdf    # System design and class structure
│   └── Test_Cases.pdf         # Functional and validation test cases
│
├── README.md
</pre>

---

## Documentation
<ul>
  <li>
    <b>Design Document</b><br>
    Describes the system architecture, class hierarchy, and overall workflow.
  </li>
  <li>
    <b>Test Cases</b><br>
    Includes functional, validation, and integration test scenarios.
  </li>
</ul>

<p>
Both documents are available in the <code>docs/</code> directory.
</p>

---

## Testing Approach
<ul>
  <li>Manual unit testing of individual vehicle classes</li>
  <li>Validation testing for user inputs</li>
  <li>Integration testing for complete configuration flows</li>
  <li>Verification of error handling for invalid selections</li>
</ul>

---

## Author
<p>
<b>Pranav Deshmukh</b><br>
Python | SQL | Power BI | Data Analytics
</p>

---

## Note
<p>
This project was developed to demonstrate core Python programming concepts, Object-Oriented Design, and basic software development practices.
</p>
