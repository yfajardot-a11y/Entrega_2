import os
import pandas as pd

#os.system("blastn")
#print(os.listdir())

query = "./query/4JUL_consensus.fasta"
#if os.path.exists(query):
#    print(f"El archivo '{query}' sí se encontró.")
#else:
#    pass


database = "./database/database_viruses_noref"
base_name = query.split('/')[-1].split('.')[0]
output_file = f'./blast_results/blast_results_{base_name}.tsv'
comando_blast = f'blastn -query {query} -db {database} -outfmt \"6 qseqid pident evalue stitle qcovs bitscore sseq\" -out {output_file}'

print(f"--------Ejecutando BLAST--------")
print(f"Query: {query}")
print(f"Database: {database}")
os.system(comando_blast)
print(f"--------BLAST terminado. Resultados guardados en {output_file}--------")

print(f"\nCargando resultados BLAST desde {output_file}...")
df_blast = pd.read_csv(output_file, sep='\t', header=None)

columna_a_dividir = 3
split_data = df_blast[columna_a_dividir].str.split('|', expand=True)
df = pd.concat([df_blast.drop(columns=[columna_a_dividir]), split_data], axis=1)
df.columns = range(df.shape[1])

output_procesado_file = f'./blast_results/blast_results_{base_name}_procesado.csv'
df.to_csv(output_procesado_file, sep=',', index=False)

print(f"\n¡DataFrame procesado guardado exitosamente en: {output_procesado_file}!")
print(f"Columnas finales: {list(df.columns)}")
print(df.head())
