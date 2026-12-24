# Roblox+

Projeto experimental para estudar melhorias de interface e personalização no Roblox para Android, preservando o funcionamento dos serviços oficiais.

## Objetivo inicial

- Mapear os recursos de interface presentes no APK fornecido pelo próprio usuário.
- Identificar como as fontes padrão são referenciadas.
- Planejar o **Font Studio**, que permitirá escolher uma fonte personalizada e restaurar a configuração original.
- Desenvolver componentes próprios do Roblox+ sem redistribuir arquivos proprietários do Roblox.

## Estrutura

- `docs/apk-asset-map.md`: inventário textual dos recursos identificados na análise inicial.
- `tools/list_apk_fonts.py`: lista localmente os arquivos de fontes encontrados em um APK, sem copiar ou enviar esses arquivos.
- `assets/imported-fonts/`: pasta reservada para fontes que o usuário tenha direito de usar e importar.

## Importante

Este repositório não contém o APK do Roblox nem cópias de seus recursos proprietários. Não publique aqui o APK, bibliotecas, fontes ou outros arquivos extraídos do aplicativo. A análise local deve respeitar as licenças aplicáveis e os termos do serviço.

O projeto ainda está em fase de investigação. A presença de um recurso no APK não significa que ele possa ser substituído com segurança ou que o Roblox carregará uma versão modificada.
