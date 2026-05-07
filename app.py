#!/usr/bin/env python3
from flask import Flask, request, jsonify, session
import json

app = Flask(__name__)
app.secret_key = "changeme"

mainlist = ["import", "exec", "eval", "os", "open", "read", "system", "module", "write", "."]

def get_context():
  if "blacklist" not in session:
    session["blacklist"] = mainlist[:]
  return session["blacklist"]

def jail(userInput: str):
  blacklist = session.get("blacklist", mainlist[:])

  for word in blacklist:
    if word in userInput:
      return "Bad input detected!"

  output = []
  def tprint(*args, **kwargs): output.append(" ".join(str(a) for a in args))

  globalContext = { "blacklist": blacklist, "print": tprint, }

  try:
    exec(userInput, globalContext)
    session["blacklist"] = globalContext.get("blacklist")
    session.modified = True
  except Exception as e:
    return f"Error: {e}"

  if userInput == "del(blacklist)": return "You probably broke the program, but you're close! Refresh the page and try again!"
  return "\n".join(output) if output else ""
  
@app.route("/")
def index():
  session.clear()
  source = """blacklist = ["import", "exec", "eval", "os", "open", "read", "system", "module", "write", "."]

def jail():
  while True:
    try:
      userInput = input(">>> ")

      for word in blacklist:
        if word in userInput:
          print("Bad input detected!")
          break

      else:
        exec(userInput)

    except Exception as e:
      print("Error:", e)


if __name__ == "__main__":
  jail()"""

  return f"""
<!DOCTYPE html>
<html>
<head>
  <title>pyjail</title>
  <style>
    body {{ background:#0f0f0f; color:#eaeaea; font-family:monospace; padding:20px; }}
    #out {{ white-space:pre-wrap; margin-top:10px; }}
    pre, input {{
      background:#111;
      color:#fff;
      border:1px solid #333;
      padding:8px 12px;
      box-sizing:border-box;
      margin:0;
      width:100%;
    }}
    pre {{ overflow-x:auto; }}
  </style>
</head>
<body>
  <div style="display: flex; flex-direction: column; gap: 8px;">
    <h3>[pyjail]</h3>
    <div>Try to read the flag from flag.txt!</div>

    <h4>Source:</h4>
    <pre><code>{source}</code></pre>

    <details>
      <summary>Hint</summary>
      <div>Do you really need to bypass the blacklist?</div>
    </details>

    <input id="inp" placeholder=">>>">
    <div id="out"></div>
  </div>

  <script>
    const inp = document.getElementById("inp");
    const out = document.getElementById("out");

    inp.addEventListener("keydown", async (e) => {{
      if (e.key === "Enter") {{
        const cmd = inp.value;
        inp.value = "";

        const res = await fetch("/run", {{
          method: "POST",
          headers: {{"Content-Type": "application/json"}},
          body: JSON.stringify({{code: cmd}})
        }});

        const data = await res.json();
        out.textContent += ">>> " + cmd + "\\n" + data.output + "\\n";
        out.scrollTop = out.scrollHeight;
      }}
    }});
  </script>
</body>
</html>
"""

@app.route("/run", methods=["POST"])
def run():
  data = request.get_json()
  code = data.get("code", "")
  result = jail(code)
  return jsonify({"output": result})

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)