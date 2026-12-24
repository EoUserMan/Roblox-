# Mapa inicial de recursos do APK

Este documento registra apenas nomes e observações da inspeção estática inicial. Os arquivos originais não são incluídos neste repositório.

## Recursos identificados

- `assets/content/guac/defaultConfigs/GuacDefaultPolicy-GlobalDist.json`
- `assets/content/guac/defaultConfigs/GuacDefaultPolicy-CJVDist.json`
- `assets/content/guac/defaultConfigs/GuacDefaultPolicy-VNGGamesDist.json`
- `assets/content/font-mappings.json`
- `assets/content/shaders_vulkan_mobile.pack`
- `assets/content/shaders_glsles3.pack`
- `assets/content/UniversalApp.rbxm`
- `assets/content/InExperience.rbxm`
- `assets/content/CoreScriptLocalization.csv`

## Observações

- O pacote contém configurações de recursos (feature flags) para diferentes distribuições.
- As configurações mencionam recursos como busca, notificações, tema e compartilhamento.
- A existência dessas configurações não prova que sejam editáveis pelo usuário.
- O arquivo `font-mappings.json` é um ponto de partida para mapear referências de fontes; ainda é necessário confirmar quais arquivos físicos correspondem a cada referência.
- A inspeção inicial não concluiu a decodificação do AndroidManifest.xml nem testou o aplicativo em execução.
- Não foi confirmada uma forma suportada de substituir os recursos internos do Roblox.

## Próxima etapa: Font Studio

1. Inventariar localmente os arquivos de fontes do APK.
2. Relacionar cada arquivo a suas referências no mapeamento de fontes.
3. Projetar importação de fontes próprias e restauração segura.
4. Testar a viabilidade sem alterar autenticação, compras, integridade ou restrições da plataforma.
