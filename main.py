from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse

app = FastAPI(title="Ledger School Week 0")


@app.get("/", response_class=PlainTextResponse)
def hello_ledger() -> str:
    """Smallest possible route: kitchen speaks, no plate design yet.

    Without PlainTextResponse, FastAPI JSON-encodes a str and the
    browser shows "Hello Ledger" with quotes.
    """
    return "Hello Ledger"


@app.get("/html-kit", response_class=HTMLResponse)
def html_crash_kit() -> str:
    """The only HTML tags you need for Weeks 1–5. Read the comments in the page."""
    return """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Week 0 HTML kit</title>
  </head>
  <body>
    <h1>HTML crash kit</h1>
    <p>These tags are enough for the Expense Tracker forms and lists.</p>

    <h2>form + input + select</h2>
    <form action="/" method="get">
      <label>
        Amount
        <input type="number" name="amount" id="amount" step="0.01">
      </label>
      <label>
        Installment type
        <select name="installment_type" id="installment-type">
          <option value="single">single</option>
          <option value="monthly">monthly</option>
          <option value="biweekly">biweekly</option>
        </select>
      </label>
      <button type="submit">Submit (does nothing useful yet)</button>
    </form>

    <h2>table</h2>
    <table>
      <thead>
        <tr>
          <th>id</th>
          <th>amount</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>1</td>
          <td>120.00</td>
        </tr>
      </tbody>
    </table>
  </body>
</html>
"""
