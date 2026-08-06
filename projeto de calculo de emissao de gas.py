# =============================================================================
#  Sistema de Monitoramento de Emissão de Gás
# =============================================================================

# Listas globais (banco de dados em memória)
regioes, satelites, coletas, analistas, alertas, relatorios = [], [], [], [], [], []
_id = {e: 1 for e in ("regiao","satelite","coleta","analista","alerta","relatorio")}

# ── Auxiliares ────────────────────────────────────────────────────────────────

def linha():       print("─" * 60)
def pausar():      input("\n  [ Enter para continuar... ]")
def prox_id(e):    v = _id[e]; _id[e] += 1; return v

def titulo(t):
    linha(); print(f"  {t}"); linha()

def num_pos(s, campo):
    """Valida número positivo. Retorna float ou None."""
    try:
        v = float(s)
        if v > 0: return v
        print(f"  ✗ {campo} deve ser maior que zero.")
    except ValueError:
        print(f"  ✗ {campo} inválido.")
    return None

def escolha(opcoes, label="  Escolha"):
    """Exibe lista numerada e retorna item escolhido ou primeiro como padrão."""
    for i, o in enumerate(opcoes, 1): print(f"    {i}. {o}")
    try:    return opcoes[int(input(f"{label}: ")) - 1]
    except: return opcoes[0]

def achar(lista, campo, valor):
    """Busca item na lista pelo campo/valor. Retorna o item ou None."""
    return next((x for x in lista if x[campo] == valor), None)

# ── Regiões ───────────────────────────────────────────────────────────────────

def listar_regioes():
    titulo("REGIÕES")
    if not regioes: print("  Nenhuma região cadastrada."); return
    for r in regioes:
        print(f"  [{r['id']:>3}] {r['nome']:<28} | {r['bioma']:<15} | {r['estado']}")

def cadastrar_regiao():
    titulo("CADASTRAR REGIÃO")
    nome = input("  Nome   : ").strip()
    if not nome: print("  ✗ Nome vazio."); return
    if achar(regioes, "nome", nome): print("  ✗ Nome já existe."); return
    bioma  = input("  Bioma  : ").strip()
    estado = input("  UF     : ").strip().upper()
    try:
        lat, lon, area = float(input("  Lat    : ")), float(input("  Lon    : ")), float(input("  Área km²: "))
    except ValueError: print("  ✗ Valor inválido."); return
    r = {"id": prox_id("regiao"), "nome": nome, "bioma": bioma, "estado": estado,
         "latitude": lat, "longitude": lon, "area_km2": area}
    regioes.append(r)
    print(f"  ✔ Região '{nome}' cadastrada (ID {r['id']}).")

def buscar_bioma():
    titulo("BUSCAR POR BIOMA")
    b = input("  Bioma: ").strip().lower()
    res = [r for r in regioes if b in r["bioma"].lower()]
    if not res: print("  Nenhum resultado.")
    else:
        for r in res: print(f"  • {r['nome']} — {r['estado']} ({r['area_km2']} km²)")

# ── Satélites ─────────────────────────────────────────────────────────────────

def listar_satelites():
    titulo("SATÉLITES")
    if not satelites: print("  Nenhum satélite cadastrado."); return
    for s in satelites:
        print(f"  [{s['id']:>3}] {s['nome']:<20} | {s['agencia']:<10} | {s['altitude_km']} km")

def cadastrar_satelite():
    titulo("CADASTRAR SATÉLITE")
    nome = input("  Nome     : ").strip()
    agencia = input("  Agência  : ").strip()
    try:    alt = float(input("  Altitude (km): "))
    except: print("  ✗ Valor inválido."); return
    lanc = input("  Lançamento (DD/MM/AAAA): ").strip()
    s = {"id": prox_id("satelite"), "nome": nome, "agencia": agencia,
         "altitude_km": alt, "lancamento": lanc}
    satelites.append(s)
    print(f"  ✔ Satélite '{nome}' cadastrado (ID {s['id']}).")

# ── Coletas ───────────────────────────────────────────────────────────────────

def listar_coletas():
    titulo("COLETAS")
    if not coletas: print("  Nenhuma coleta registrada."); return
    for c in coletas:
        sat = achar(satelites,"id",c["id_satelite"]); reg = achar(regioes,"id",c["id_regiao"])
        print(f"  [{c['id']:>3}] {c['data']} {c['hora']} | {sat['nome']:<18} → {reg['nome']:<22} | {c['tipo']}")

def registrar_coleta():
    titulo("REGISTRAR COLETA")
    if not satelites or not regioes: print("  ✗ Cadastre satélite e região antes."); return
    listar_satelites()
    try:    id_s = int(input("\n  ID satélite: "))
    except: print("  ✗ ID inválido."); return
    if not achar(satelites,"id",id_s): print("  ✗ Satélite não encontrado."); return
    listar_regioes()
    try:    id_r = int(input("\n  ID região: "))
    except: print("  ✗ ID inválido."); return
    if not achar(regioes,"id",id_r): print("  ✗ Região não encontrada."); return
    data = input("  Data (DD/MM/AAAA): ").strip()
    hora = input("  Hora (HH:MM)     : ").strip()
    print("  Tipo de dado:")
    tipo   = escolha(("Imagem óptica","Imagem de radar","Dados espectrais","Outro"))
    print("  Status:")
    status = escolha(("Pendente","Processado","Com erro"))
    c = {"id": prox_id("coleta"), "id_satelite": id_s, "id_regiao": id_r,
         "data": data, "hora": hora, "tipo": tipo, "status": status}
    coletas.append(c)
    print(f"  ✔ Coleta #{c['id']} registrada.")

# ── Analistas ─────────────────────────────────────────────────────────────────

def listar_analistas():
    titulo("ANALISTAS")
    if not analistas: print("  Nenhum analista cadastrado."); return
    for a in analistas:
        print(f"  [{a['id']:>3}] {a['nome']:<30} | {a['orgao']:<15} | {a['nivel']}")

def cadastrar_analista():
    titulo("CADASTRAR ANALISTA")
    nome  = input("  Nome  : ").strip()
    email = input("  E-mail: ").strip().lower()
    if achar(analistas,"email",email): print("  ✗ E-mail já cadastrado."); return
    orgao = input("  Órgão : ").strip()
    print("  Nível de acesso:")
    nivel = escolha(("Básico","Intermediário","Avançado","Administrador"))
    a = {"id": prox_id("analista"), "nome": nome, "email": email, "orgao": orgao, "nivel": nivel}
    analistas.append(a)
    print(f"  ✔ Analista '{nome}' cadastrado (ID {a['id']}).")

# ── Alertas ───────────────────────────────────────────────────────────────────

def _resumo_alertas():
    for a in alertas:
        ana = achar(analistas,"id",a["id_analista"])
        print(f"  [{a['id']:>3}] {a['data']} | {a['area_ha']:>10.2f} ha | {a['sev']:<8} | {a['status']:<12} | {ana['nome']}")

def listar_alertas():
    titulo("ALERTAS"); (_resumo_alertas() if alertas else print("  Nenhum alerta."))

def emitir_alerta():
    titulo("EMITIR ALERTA")
    if not coletas or not analistas: print("  ✗ Cadastre coleta e analista antes."); return
    listar_coletas()
    try:    id_c = int(input("\n  ID coleta  : "))
    except: print("  ✗ Inválido."); return
    if not achar(coletas,"id",id_c): print("  ✗ Coleta não encontrada."); return
    listar_analistas()
    try:    id_a = int(input("\n  ID analista: "))
    except: print("  ✗ Inválido."); return
    if not achar(analistas,"id",id_a): print("  ✗ Analista não encontrado."); return
    area = None
    while area is None: area = num_pos(input("  Área desmatada (ha): "), "Área")
    print("  Severidade:")
    sev  = escolha(("Baixo","Médio","Alto","Crítico"))
    data = input("  Data (DD/MM/AAAA): ").strip()
    al   = {"id": prox_id("alerta"), "id_coleta": id_c, "id_analista": id_a,
            "area_ha": area, "sev": sev, "status": "Pendente", "data": data}
    alertas.append(al)
    print(f"  ✔ Alerta #{al['id']} emitido — {area} ha / {sev} / Pendente.")

def atualizar_status():
    titulo("ATUALIZAR STATUS")
    if not alertas: print("  Nenhum alerta."); return
    _resumo_alertas()
    try:    id_al = int(input("\n  ID alerta: "))
    except: print("  ✗ Inválido."); return
    al = achar(alertas,"id",id_al)
    if not al: print("  ✗ Não encontrado."); return
    fluxo = {"Pendente":"Confirmado","Confirmado":"Encerrado"}
    if al["status"] not in fluxo: print(f"  ✗ Já '{al['status']}', não pode avançar."); return
    novo = fluxo[al["status"]]
    if input(f"  '{al['status']}' → '{novo}'? (s/n): ").lower() == "s":
        al["status"] = novo; print(f"  ✔ Status: {novo}.")

# ── Relatórios ────────────────────────────────────────────────────────────────

def listar_relatorios():
    titulo("RELATÓRIOS DE CARBONO")
    if not relatorios: print("  Nenhum relatório."); return
    total = 0.0
    for r in relatorios:
        al  = achar(alertas,"id",r["id_alerta"])
        col = achar(coletas,"id",al["id_coleta"]) if al else None
        reg = achar(regioes,"id",col["id_regiao"]) if col else None
        nome_reg = reg["nome"] if reg else "?"
        total += r["co2"]
        print(f"  [{r['id']:>3}] Alerta #{r['id_alerta']} | {nome_reg:<25} | CO2: {r['co2']:>12,.2f} t | {r['met']}")
    linha(); print(f"  TOTAL CO2: {total:,.2f} t")

def gerar_relatorio():
    titulo("GERAR RELATÓRIO DE CARBONO")
    ids_com = {r["id_alerta"] for r in relatorios}
    disp = [a for a in alertas if a["status"] == "Confirmado" and a["id"] not in ids_com]
    if not disp: print("  ✗ Nenhum alerta confirmado disponível."); return
    for a in disp: print(f"  [{a['id']:>3}] {a['data']} | {a['area_ha']:>10.2f} ha | {a['sev']}")
    try:    id_al = int(input("\n  ID alerta: "))
    except: print("  ✗ Inválido."); return
    al = next((a for a in disp if a["id"] == id_al), None)
    if not al: print("  ✗ Não disponível."); return
    print("  Metodologia:")
    met  = escolha(("IPCC","SEEG","GFW","Outra"))
    data = input("  Data (DD/MM/AAAA): ").strip()
    co2  = round(al["area_ha"] * 150, 2)
    r    = {"id": prox_id("relatorio"), "id_alerta": id_al, "co2": co2, "met": met, "data": data}
    relatorios.append(r)
    print(f"  ✔ Relatório #{r['id']} gerado | CO2: {co2:,.2f} t | {met}")

# ── Estatísticas e Sobre ──────────────────────────────────────────────────────

def estatisticas():
    titulo("PAINEL DE ESTATÍSTICAS")
    dados = [
        ("Regiões",   len(regioes)),   ("Satélites",  len(satelites)),
        ("Coletas",   len(coletas)),   ("Analistas",  len(analistas)),
        ("Alertas",   len(alertas)),
        ("  Pendentes",   sum(1 for a in alertas if a["status"]=="Pendente")),
        ("  Confirmados", sum(1 for a in alertas if a["status"]=="Confirmado")),
        ("  Encerrados",  sum(1 for a in alertas if a["status"]=="Encerrado")),
        ("Relatórios",len(relatorios)),
        ("Área total desmatada", f"{sum(a['area_ha'] for a in alertas):,.2f} ha"),
        ("CO2 total estimado",   f"{sum(r['co2'] for r in relatorios):,.2f} t"),
    ]
    for label, val in dados: print(f"  {label:<28}: {val}")

def sobre():
    titulo("SOBRE O SISTEMA")
    print(
        "  O sistema monitora áreas florestais via dados satelitais, centralizando\n"
        "  regiões, coletas, alertas de desmatamento e relatórios de emissão de CO2.\n"
        "  Usa Python para automatizar validações, cálculos e apoiar órgãos como\n"
        "  IBAMA e INPE na fiscalização ambiental.\n"
    )
    linha(); print("  Integrantes:")
    for nome, rm in [
        ("Gustavo Neri Andrade","RM 572722"), ("Miguel Vieira Martins","RM 571978"),
        ("Carlos Americo Machado Brambilla","RM 571250"),
        ("Thiago Vendrami Luca","RM 572942"), ("Murilo da Silva Lourenço","RM 573959"),
    ]: print(f"    • {nome:<35} {rm}")

# ── Menus ─────────────────────────────────────────────────────────────────────

def submenu(titulo_menu, opcoes):
    """
    Exibe um submenu genérico e executa a função correspondente à opção.

    Parâmetros:
        titulo_menu (str): título exibido no topo do submenu
        opcoes (dict): mapeamento de string → (label, função)
    """
    while True:
        titulo(titulo_menu)
        for k, (label, _) in opcoes.items(): print(f"  {k}. {label}")
        print("  0. Voltar"); linha()
        op = input("  Opção: ").strip()
        if op == "0": break
        elif op in opcoes: opcoes[op][1]()
        else: print("  ✗ Opção inválida.")
        pausar()

def menu_principal():
    """Loop principal do sistema."""
    menus = {
        "1": ("Regiões",            lambda: submenu("REGIÕES", {
                "1":("Cadastrar",cadastrar_regiao), "2":("Listar",listar_regioes), "3":("Buscar por bioma",buscar_bioma)})),
        "2": ("Satélites",          lambda: submenu("SATÉLITES", {
                "1":("Cadastrar",cadastrar_satelite), "2":("Listar",listar_satelites)})),
        "3": ("Coletas",            lambda: submenu("COLETAS", {
                "1":("Registrar",registrar_coleta), "2":("Listar",listar_coletas)})),
        "4": ("Analistas",          lambda: submenu("ANALISTAS", {
                "1":("Cadastrar",cadastrar_analista), "2":("Listar",listar_analistas)})),
        "5": ("Alertas",            lambda: submenu("ALERTAS", {
                "1":("Emitir",emitir_alerta), "2":("Atualizar status",atualizar_status), "3":("Listar",listar_alertas)})),
        "6": ("Relatórios Carbono", lambda: submenu("RELATÓRIOS", {
                "1":("Gerar relatório",gerar_relatorio), "2":("Listar",listar_relatorios)})),
        "7": ("Estatísticas",       estatisticas),
        "8": ("Sobre o Sistema",    sobre),
    }
    while True:
        titulo("Sistema de Monitoramento de Emissão de Gás")
        for k, (label, _) in menus.items(): print(f"  {k}. {label}")
        print("  0. Sair"); linha()
        op = input("  Opção: ").strip()
        if op == "0": linha(); print("  Encerrando o sistema. Até logo!"); linha(); break
        elif op in menus:
            menus[op][1]()
            if op in ("7","8"): pausar()
        else:
            print("  ✗ Opção inválida."); pausar()

if __name__ == "__main__":
    menu_principal()