from deep_translator import GoogleTranslator
linguagens_suportadas = GoogleTranslator().get_supported_languages()


def teste (mensagem):
    linguagem = mensagem.split()[1] 
    obejtraducao = " ".join(mensagem.split()[2:])
    tradutor = GoogleTranslator(source="auto", target=linguagem)
    tradução = tradutor.translate(obejtraducao)
    return tradução


def verifica_dicionario (mensagem2):
    dicionario = mensagem2.split()[1] 
    if dicionario in linguagens_suportadas:
        afirmativo = 'sim, consigo traduzir, manda bala padrin'
        return afirmativo
    else:
        negativo = 'xeee mano, será que vc digitou certo? não lembro dessa lingua não'
        return negativo