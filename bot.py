from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import pandas as pd

FILE_NAME = "ABSENSI_MOTOR_SIAP_PAKAI.xlsx"

def update_absensi(nama, tanggal):
    df = pd.read_excel(FILE_NAME)

    # rapikan semua kolom
    df.columns = df.columns.astype(str).str.strip()

    # bikin mapping kolom (biar fleksibel)
    columns_lower = {col.lower(): col for col in df.columns}

    tanggal = str(tanggal).strip()

    print("KOLOM TERBACA:", df.columns.tolist())

    # ambil nama kolom asli
    nama_col = columns_lower.get("nama")
    if not nama_col:
        raise ValueError("Kolom NAMA tidak ditemukan")

    # cek kolom tanggal
    if tanggal not in df.columns:
        raise ValueError(f"Tanggal {tanggal} tidak ada di Excel")

    # cek nama
    if nama not in df[nama_col].values:
        raise ValueError(f"Nama {nama} tidak ditemukan")

    # update
    df.loc[df[nama_col] == nama, tanggal] = 1

    df.to_excel(FILE_NAME, index=False, engine='openpyxl')


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = update.message.text

        if "," not in text:
            await update.message.reply_text("❌ Format: Nama, Tanggal\nContoh: Budi, 26")
            return

        nama, tanggal = text.split(",", 1)

        nama = nama.strip()
        tanggal = tanggal.strip()

        if not tanggal.isdigit():
            await update.message.reply_text("❌ Tanggal harus angka")
            return

        update_absensi(nama, tanggal)

        await update.message.reply_text(f"✅ {nama} tanggal {tanggal} berhasil dicatat")

    except Exception as e:
        print("ERROR:", e)
        await update.message.reply_text(f"❌ {e}")


app = ApplicationBuilder().token("8611940999:AAESynFKjGdCQPGl78WMpIoDIE_PvuwsGEM").build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

import asyncio

async def main():
    app = ApplicationBuilder().token("ISI_TOKEN_KAMU").build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())