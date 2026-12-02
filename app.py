
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="My Calculator",
    page_icon="🧮"
)

html = """
<!DOCTYPE html>
<html>
<head>
<style>
body {
    background: #202020;
    font-family: Arial;
    color: white;
}
.calculator {
    max-width: 380px;
    margin: 15px auto;
    background: #202020;
    padding: 15px;
    border-radius: 15px;
}
h2 {
    text-align: center;
}
#display {
    width: 100%;
    height: 85px;
    background: #303030;
    color: white;
    font-size: 38px;
    text-align: right;
    border: none;
    border-radius: 8px;
    margin-bottom: 15px;
    box-sizing: border-box;
    padding: 10px;
}
.buttons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
}
button {
    height: 65px;
    font-size: 22px;
    border: none;
    border-radius: 7px;
    background: #3b3b3b;
    color: white;
    cursor: pointer;
}
button:hover {
    background: #555;
}
.operator {
    background: #505050;
}
.equal {
    background: #0078d4;
}
.clear {
    background: #654747;
}
</style>
</head>

<body>
<div class="calculator">

<h2>My Calculator</h2>

<input id="display" value="0" readonly>

<div class="buttons">

<button class="clear" onclick="clearAll()">C</button>
<button onclick="backspace()">⌫</button>
<button onclick="percent()">%</button>
<button class="operator" onclick="setOperator('/')">÷</button>

<button onclick="number('7')">7</button>
<button onclick="number('8')">8</button>
<button onclick="number('9')">9</button>
<button class="operator" onclick="setOperator('*')">×</button>

<button onclick="number('4')">4</button>
<button onclick="number('5')">5</button>
<button onclick="number('6')">6</button>
<button class="operator" onclick="setOperator('-')">−</button>

<button onclick="number('1')">1</button>
<button onclick="number('2')">2</button>
<button onclick="number('3')">3</button>
<button class="operator" onclick="setOperator('+')">+</button>

<button onclick="sign()">+/-</button>
<button onclick="number('0')">0</button>
<button onclick="decimal()">.</button>
<button class="equal" onclick="calculate()">=</button>

</div>
</div>

<script>

let display = document.getElementById("display");
let current = "0";
let first = null;
let operator = null;
let reset = false;

function show() {
    display.value = current;
}

function number(n) {
    if (reset || current === "Error") {
        current = n;
        reset = false;
    } else {
        current = current === "0" ? n : current + n;
    }
    show();
}

function setOperator(op) {
    if (current === "Error") return;

    if (operator !== null && !reset) {
        calculate();
    }

    first = Number(current);
    operator = op;
    reset = true;
}

function calculate() {
    if (operator === null || first === null || reset) return;

    let second = Number(current);
    let result;

    if (operator === "+") {
        result = first + second;
    }
    else if (operator === "-") {
        result = first - second;
    }
    else if (operator === "*") {
        result = first * second;
    }
    else if (operator === "/") {
        if (second === 0) {
            current = "Error";
            first = null;
            operator = null;
            reset = true;
            show();
            return;
        }
        result = first / second;
    }

    current = String(Number(result.toPrecision(12)));
    first = null;
    operator = null;
    reset = true;
    show();
}

function clearAll() {
    current = "0";
    first = null;
    operator = null;
    reset = false;
    show();
}

function backspace() {
    if (reset || current === "Error") {
        current = "0";
        reset = false;
    } else {
        current = current.length > 1
            ? current.slice(0, -1)
            : "0";
    }
    show();
}

function decimal() {
    if (reset || current === "Error") {
        current = "0.";
        reset = false;
    } else if (!current.includes(".")) {
        current += ".";
    }
    show();
}

function sign() {
    if (current !== "0" && current !== "Error") {
        current = String(-Number(current));
        show();
    }
}

function percent() {
    if (current !== "Error") {
        current = String(Number(current) / 100);
        show();
    }
}

document.addEventListener("keydown", function(e) {

    if (e.key >= "0" && e.key <= "9") {
        number(e.key);
    }
    else if (e.key === "+") {
        setOperator("+");
    }
    else if (e.key === "-") {
        setOperator("-");
    }
    else if (e.key === "*") {
        setOperator("*");
    }
    else if (e.key === "/") {
        e.preventDefault();
        setOperator("/");
    }
    else if (e.key === "Enter" || e.key === "=") {
        e.preventDefault();
        calculate();
    }
    else if (e.key === "Backspace") {
        backspace();
    }
    else if (e.key === "Escape") {
        clearAll();
    }
    else if (e.key === ".") {
        decimal();
    }
    else if (e.key === "%") {
        percent();
    }

});

</script>
</body>
</html>
"""

components.html(html, height=550, scrolling=False)



    
