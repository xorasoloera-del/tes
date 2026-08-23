import ast
import operator as op
import math
from fansx import *

__MODULE__ = "ᴄᴀʟᴄᴜʟᴀᴛᴏʀ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴋᴀʟᴋᴜʟᴀᴛᴏʀ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}calc</code> [ᴇᴋsᴘʀᴇsɪ]
     | ᴍᴇɴɢʜɪᴛᴜɴɢ ᴍᴀᴛᴇᴍᴀᴛɪᴋᴀ (ᴅᴀsᴀʀ & sᴀɪɴs)

⪩ ᴄᴏɴᴛᴏʜ :
     <code>.{0}calc (10 + 5) * sin(pi/2)</code>
     <code>.{0}calc sqrt(64) + 2**5</code></b></blockquote>
"""

# Mapping operator untuk keamanan
operators = {
    ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul,
    ast.Div: op.truediv, ast.Pow: op.pow, ast.USub: op.neg, ast.UAdd: op.pos
}

allowed_functions = {
    "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, 
    "tan": math.tan, "log": math.log, "log10": math.log10, 
    "exp": math.exp, "abs": abs, "factorial": math.factorial
}

allowed_names = {"pi": math.pi, "e": math.e}

def eval_(node):
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, ast.Name):
        if node.id.lower() in allowed_names: return allowed_names[node.id.lower()]
        raise NameError(f"Konstanta '{node.id}' tidak dikenal")
    if isinstance(node, ast.BinOp):
        return operators[type(node.op)](eval_(node.left), eval_(node.right))
    if isinstance(node, ast.UnaryOp):
        return operators[type(node.op)](eval_(node.operand))
    if isinstance(node, ast.Call):
        if node.func.id.lower() in allowed_functions:
            return allowed_functions[node.func.id.lower()](*[eval_(arg) for arg in node.args])
        raise NameError(f"Fungsi '{node.func.id}' tidak dikenal")
    raise TypeError(f"Ekspresi tidak didukung")

@PY.UBOT("calc")
@PY.TOP_CMD
async def calc_handler(client, message):
    if len(message.command) < 2:
        return await message.reply("<blockquote><b>⚠️ ɢᴜɴᴀᴋᴀɴ: <code>.calc [ᴇᴋsᴘʀᴇsɪ]</code></b></blockquote>")

    input_text = " ".join(message.command[1:])
    # Normalisasi operator
    expr = input_text.lower().replace("x", "*").replace(":", "/").replace("^", "**")

    try:
        result = eval_(ast.parse(expr, mode='eval').body)
        
        # Formatting hasil
        res = round(result, 4) if isinstance(result, float) else result
        
        pesan = (
            f"<blockquote><b>📊 ʜᴀsɪʟ ᴋᴀʟᴋᴜʟᴀsɪ</b>\n\n"
            f"<b>• ᴇᴋsᴘʀᴇsɪ :</b> <code>{input_text}</code>\n"
            f"<b>• ʜᴀsɪʟ    :</b> <code>{res}</code></blockquote>"
        )
        await message.reply(pesan)
    except Exception as e:
        await message.reply(f"<blockquote><b>❌ ᴇʀʀᴏʀ:</b> <code>{str(e)}</code></blockquote>")
