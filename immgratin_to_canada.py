
import pandas as pd

df = pd.read_csv('/content/imigrantes_canada.csv')
df

df.info()

df.set_index('País', inplace=True)

anos = list(map(str, range(1980, 2014)))

brasil = df.loc['Brasil', anos]

brasil

brasil_dict = {'ano' : brasil.index.tolist(), 'imigrantes' : brasil.values.tolist()}
dados_brasil = pd.DataFrame(brasil_dict)

dados_brasil

import matplotlib.pyplot as plt

plt.figure(figsize = (8, 4))
plt.plot(dados_brasil['ano'], dados_brasil['imigrantes'])
plt.title('Imigração do Brasi para o Canadá')
plt.xlabel('Ano')
plt.ylabel('Número de imigrantes')
plt.xticks(['1980', '1985', '1990', '1995', '2000', '2005', '2010'])
plt.show()

fig, ax = plt.subplots(figsize = (8, 4))
ax.plot(dados_brasil['ano'], dados_brasil['imigrantes'], lw=3, color='r')
ax.xaxis.set_major_locator(plt.MultipleLocator(5))
ax.set_title('Imigração do Brasil para o Canadá\n1980 a 2013', fontsize= 18, loc='left')
ax.set_xlabel('Ano', fontsize=14)
ax.xaxis.set_tick_params(labelsize=12)
ax.yaxis.set_tick_params(labelsize=12)
ax.set_ylabel('Número de imigrantes', fontsize=14)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

fig.savefig('imigrantes_brasil.png', transparent=False, dpi=300, bbox_inches='tight')
plt.show()

fig, axs = plt.subplots(1, 2, figsize = (15, 5))

axs[0].plot(dados_brasil['ano'], dados_brasil['imigrantes'])
axs[0].set_title('Imigração do Brasil para o Canadá\n1980 a 2013')
axs[0].set_xlabel('Ano')
axs[0].set_ylabel('Número de imigrantes')
axs[0].xaxis.set_major_locator(plt.MultipleLocator(5))
axs[0].grid()


axs[1].boxplot(dados_brasil['imigrantes'])
axs[1].set_title('Boxplot da imigração do Brasil para o Canadá\n1980 a 2013')
axs[1].set_xlabel('Brasil')
axs[1].set_ylabel('Número de imigrantes')
axs[1].grid()


plt.show()

dados_brasil.describe()

fig, axs = plt.subplots(2, 2, figsize = (10, 6))
fig.subplots_adjust(hspace = 0.5, wspace=0.3)
fig.suptitle('Imigração dos 4 maiores países da América do Sul para o Canadá\n1980 a 2013')

axs[0, 0].plot(df.loc['Brasil', anos])
axs[0, 0].set_title('Brasil')


axs[0, 1].plot(df.loc["Colômbia", anos])
axs[0, 1].set_title('Colômbia')


axs[1, 0].plot(df.loc['Argentina', anos])
axs[1, 0].set_title('Argentina')


axs[1, 1].plot(df.loc['Peru', anos])
axs[1, 1].set_title('Peru')

for ax in axs.flat:
  ax.xaxis.set_major_locator(plt.MultipleLocator(5))

for ax in axs.flat:
  ax.set_xlabel('Ano')
  ax.set_ylabel('Número de imigrantes')

ymin = 0
ymax = 7000

for ax in axs.ravel():
  ax.set_ylim(ymin,ymax)

plt.show()

df.head()

america_sul = df.query('Região == "América do Sul"')

america_sul

america_sul_sorted = america_sul.sort_values('Total', ascending=True)

cores = []

for pais in america_sul_sorted.index:
  if pais == 'Brasil':
    cores.append('green')
  else:
    cores.append('silver')

fig, ax = plt.subplots(figsize = (12, 5))
ax.barh(america_sul_sorted.index, america_sul_sorted['Total'], color=cores)
ax.set_title('América do sul: Brasil foi o quarto país com mais imigrantes\npara o Canadá no periódo de 1980 a 2013', loc='left', fontsize=18)
ax.set_ylabel("")
ax.set_xlabel('Número de imigrantes', fontsize=14)
ax.xaxis.set_tick_params(labelsize=12)
ax.yaxis.set_tick_params(labelsize=12)

for i, v in enumerate(america_sul_sorted['Total']):
  ax.text(v + 20, i, str(v), color='black', fontsize=10, ha='left', va='center')

ax.set_frame_on(False)

ax.get_xaxis().set_visible(False)
ax.tick_params(axis='both', which='both', length=0)

fig.savefig('Imigracao_america_sul.png', transparent=False, dpi=300, bbox_inches='tight')

plt.show()

print(fig.canvas.get_supported_filetypes())

import seaborn as sns

sns.set_theme()

top_10 = df.sort_values('Total', ascending=False).head(10)

top_10

sns.barplot(data=top_10, x=top_10.index, y='Total')

sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h')

ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h')
ax.set(title='Top 10 países com mais imigrantes para o Canadá\n1980 a 2013',
       xlabel='Número de imigrantes',
       ylabel='')

plt.show()

fig, ax = plt.subplots(figsize=(14,8))
ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h')

ax.set_title('Países com maior imigração para o Canadá\n1980 a 2013', loc='left', fontsize=16)
ax.set_xlabel('Número de Imigrantes', fontsize= 10)
ax.set_ylabel('')
plt.show()

def gerar_grafico_paleta(palette):
  fig, ax = plt.subplots(figsize=(10, 6))
  ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h', palette=palette)
  ax.set_title('Países com maior imigração para o Canadá\n1980 a 2013', loc='left', fontsize=16)
  ax.set_xlabel('Número de Imigrantes', fontsize= 10)
  ax.set_ylabel('')


  plt.show()

gerar_grafico_paleta('Blues')

gerar_grafico_paleta('Blues_r')

gerar_grafico_paleta('rocket')

gerar_grafico_paleta('coolwarm_r')

gerar_grafico_paleta('tab10')

sns.set_theme(style='dark')
gerar_grafico_paleta('tab10')

sns.set_theme(style='whitegrid')
gerar_grafico_paleta('tab10')

sns.set_theme(style='ticks')
gerar_grafico_paleta('tab10')

sns.set_theme(style='white')
gerar_grafico_paleta('tab10')

fig, ax = plt.subplots(figsize=(8, 4))
ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h', palette='tab10')

ax.set_title('Países com maior imigração para o Canadá\n1980 a 2013', loc='left', fontsize=16)
ax.set_xlabel('Número de Imigrantes', fontsize=10)
ax.set_ylabel('')
sns.despine()

plt.show()

import plotly.express as px

fig = px.line(dados_brasil, x='ano', y='imigrantes',
              title='Imigração do Brasil para o Canadá\n1980 a 2013')
fig.update_traces(line_color='red',line_width=4)
fig.update_layout(width=1000, height=500,
                  xaxis={'tickangle': -45},
                  xaxis_title='Ano',
                  yaxis_title='Número de imigrantes',
                  font_family='Arial',
                  font_size=14,
                  font_color='grey',
                  title_font_color='black',
                  title_font_size=22 )
fig.show()

america_sul.head()

df_america_clean= america_sul.drop(['Continente', 'Região', 'Total'], axis=1)
america_sul_final = df_america_clean.T

america_sul_final.head()

fig = px.line(america_sul_final, x= america_sul_final.index, y=america_sul_final.columns, color='País',
              title='Imigração dos Paises da América do Sul para o Canadá de 1980 a 2013', markers=True)
fig.update_layout(xaxis={'tickangle': -45},
                  xaxis_title='Ano',
                  yaxis_title='Número de imigrantes')

fig.show()

fig.write_html('imigracao_america_sul.html')

