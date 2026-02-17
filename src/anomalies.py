import pandas as pd
import matplotlib.pyplot as plt
# =====================

# 1
df = pd.read_excel('../data/house_prices.xlsx')
# print(df.head())

# 2 Finding Anomalies
bd= df[df['bedrooms'] == 0]
print('===BERAPA RUMAH DENGAN 0 KAMAR TIDUR===')
print(bd[['id', 'bedrooms', 'price', 'sqft_living']])

# 3 Handling Missing Values & Anomalies
print('===JUMLAH DATA KOSONG PER KOLOM===')
print(df.isnull().sum()) # bedrooms terbaca tidak ada data kosong, karena 0 dianggap sebagai nilai, bukan data kosong

df = df[df['bedrooms'] > 0]
print(f"Data setelah anomali dibuang: {df.shape[0]} baris") # 0 = jumlah baris, 1 = jumlah kolom

bersih = df.dropna()
print(bersih.isnull().sum()) # pastikan tidak ada data kosong lagi

print(f"jumlah data kotor: {df.shape[0]} baris")
print(f"jumlah data bersih: {bersih.shape[0]} baris")

# 4 Bivariate Analysis (Cek Hubungan)

# ==========
import matplotlib.ticker as ticker

# Fungsi buat ngubah angka jadi format jutaan
def jutaan(x, pos):
    return f'{x*1e-6:.1f}M' # 1.000.000 jadi 1.0M

formatter = ticker.FuncFormatter(jutaan)
plt.gca().yaxis.set_major_formatter(formatter)
# ==========

# buat scatter plot
plt.scatter(bersih['sqft_living'], bersih['price'], alpha=0.5)
# nambahin label dan judul
plt.title('Hubungan Luas Rumah vs Harga')
plt.xlabel('Luas Rumah (sqft)')
plt.ylabel('Harga (USD)')
# tambahin grid biar gampang dibaca
plt.grid(True)
# simpan sebagai gambar
plt.savefig('../output/house_price_scatter.png')
# tampilin gambar pas di run
plt.show()

print('\n\n===KORELASI ANTARA LUAS RUMAH DAN HARGA===')
print('Data menunjukkan adanya hubungan linear positif yang kuat. Setiap penambahan luas bangunan (sqft) berkontribusi langsung pada kenaikan harga rumah.')