# Lumiose Aurora Pública 1.52

Projeto independente para executar Pokémon Legends Z-A no Android, derivado de [Lumiose Native](https://github.com/simipoB/Lumiose-Native-Android). Requer os arquivos do próprio jogador. O jogo e as chaves não acompanham o aplicativo.

## Instalação

[Baixe o assistente de download para celular](https://github.com/G4BRIEL175/Lumiose-Aurora/raw/refs/heads/main/baixar.html). Abra o arquivo baixar.html no Chrome, toque em **APK para Android** e, após a verificação, em **Salvar**. Abra o APK salvo para instalar. O assistente precisa de internet e de um navegador que permita downloads a partir de arquivos locais.

Use um aparelho ARM64 com Vulkan. Recomendamos Android 12 ou superior. Embora o instalador aceite Android 8 ou superior, as bibliotecas nativas podem falhar em versões anteriores ao Android 12. A validação desta edição em aparelho físico ainda está pendente.

A edição pública usa o pacote `com.nxnative.pokemonlegendsza.aurora.publica` e tem armazenamento próprio. Exporte uma cópia da sua partida antes de importar ou editar dados.

## Recursos

- Controles Xbox, ajustes gráficos e importação de tradução PT-BR.
- Sem motor de cheats, presentes de Pokémon ou alterações nas evoluções por troca.
- Em Online, o MegaBot edita uma cópia local da partida. A lista é limitada a Greninjite, Delphoxite, Chesnaughtite, Baxcalibrite, Sceptilite, Blazikenite, Swampertite, Diancite, Mewtwonite X, Mewtwonite Y e Garchompite Z. As demais pedras continuam disponíveis pelas regras do jogo.

## Código e verificação

O ZIP de fontes inclui instruções de compilação, licenças e créditos do Lumiose Native e do PKHeX. Consulte LEIA-ME.md e NOTICE dentro do ZIP. Licença GPL-3.0 ou posterior para o projeto, com as licenças próprias das dependências.

Para montar os dois arquivos localmente, baixe e extraia o [repositório em ZIP](https://github.com/G4BRIEL175/Lumiose-Aurora/archive/refs/heads/main.zip) e execute `python3 montar.py` na pasta extraída. O script junta as partes em ordem e confere os dois arquivos com [SHA256SUMS](SHA256SUMS).
