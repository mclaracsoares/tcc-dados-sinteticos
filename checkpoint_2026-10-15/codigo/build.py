import nbformat, sys, copy
SP=sys.argv[1]; src=sys.argv[2]; dst=sys.argv[3]
nb=nbformat.read(src,as_version=4)
idx=[i for i,c in enumerate(nb.cells) if c.cell_type=='markdown' and c.source.startswith('---\n## Fechamento')][0]
rd=lambda n: open(f"{SP}/{n}",encoding='utf8').read()
new=[
 nbformat.v4.new_markdown_cell("---\n## 7. Geração sintética, método 2: Gaussian Copula\n\n### 7.1 Protocolo de validação\n\n(preenchido após a execução)"),
 nbformat.v4.new_code_cell(rd('c71b.py')),
 nbformat.v4.new_markdown_cell("### 7.2 Splitter interno e métricas\n\nTreino interno = real (só no Cenário C) + sintético; validação interna = **somente real held-out**."),
 nbformat.v4.new_code_cell(rd('c72.py')),
 nbformat.v4.new_markdown_cell("### 7.3 Nested CV (Cenários B e C)"),
 nbformat.v4.new_code_cell(rd('c73b.py')),
]
nb.cells[idx:idx]=new
nbformat.write(nb,dst)
print(idx)
