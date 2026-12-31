<div align="center">

<img src="../../assets/logo.png" width="88" alt="Icono de AIQuotaBar">

# AIQuotaBar

**Tus límites de Claude, ChatGPT, Cursor y Copilot, en vivo en la barra de menús de macOS.**<br>
Mira cuánto te queda, cuándo se reinicia y recibe un aviso *antes* de que te corten.

[![Última versión](https://img.shields.io/github/v/release/yagcioglutoprak/AIQuotaBar?label=release)](https://github.com/yagcioglutoprak/AIQuotaBar/releases/latest)
[![Estrellas](https://img.shields.io/github/stars/yagcioglutoprak/AIQuotaBar?color=yellow)](https://github.com/yagcioglutoprak/AIQuotaBar/stargazers)
[![Descargas](https://img.shields.io/github/downloads/yagcioglutoprak/AIQuotaBar/total)](https://github.com/yagcioglutoprak/AIQuotaBar/releases)
[![macOS 12+](https://img.shields.io/badge/macOS-12%2B-lightgrey?logo=apple)](#instalación)
[![Licencia: MIT](https://img.shields.io/badge/license-MIT-green.svg)](../../LICENSE)

[English](../../README.md) · Español

</div>

```bash
curl -fsSL https://raw.githubusercontent.com/yagcioglutoprak/AIQuotaBar/main/install.sh | bash
```

<p align="center"><sub>Gratis y de código abierto · Sin Electron · Sin extensión de navegador · Nada sale de tu Mac salvo las peticiones a cada servicio</sub></p>

<img src="../../assets/screens/readme-hero.png" align="right" width="350" alt="El panel de AIQuotaBar bajo su icono en la barra de menús: sesión de Claude al 78% con un aviso de 'se agota en ~1h 6m a este ritmo', más los límites de ChatGPT">

### Lo que obtienes

- **Todos los límites en un solo lugar** — la sesión de 5 horas y los topes semanales de Claude, ChatGPT Codex, Cursor y Copilot, cada uno con una cuenta regresiva en vivo hasta el reinicio.
- **Un aviso antes de chocar con el muro** — *"Se agota en ~1h a este ritmo"* cuando tu ritmo actual llegaría al límite antes del reinicio.
- **Marcas de ritmo** — una marca en cada barra muestra dónde estarías con un ritmo constante, para que sepas si conviene aflojar.
- **Una barra de menús de un vistazo** — los números se ponen naranjas y luego rojos a medida que te acercas.
- **Alertas a tu medida** — notificaciones de aviso, crítico, ritmo y "ya volvió", por servicio.
- **Historial y compartir** — tendencias de 24 horas, picos diarios, un calendario de 90 días y una imagen para compartir con un clic.
- **Cero configuración** — reutiliza las sesiones que ya tienes en tu navegador. Sin claves de API, sin copiar y pegar.

<br clear="right">

## Por qué

Me seguían cortando a mitad de sesión en Claude Pro sin ningún aviso. claude.ai no muestra tu uso hasta que chocas con el límite, y lo mismo pasa con ChatGPT, Cursor o Copilot. AIQuotaBar mantiene todos a un vistazo.

## Servicios compatibles

| Servicio | Qué mide | Cómo se conecta |
|---|---|---|
| **Claude** | Sesión de 5 horas · semanal (todos los modelos, Sonnet, Opus) | Tu sesión de navegador en claude.ai |
| **ChatGPT / Codex** | Límites de Codex de 5 horas y semanal | Tu sesión en chatgpt.com |
| **Cursor** | Uso de Auto y API de tu plan | Tu sesión en cursor.com |
| **GitHub Copilot** | Solicitudes premium este mes | Tu sesión en github.com |
| **Claude Code** | Mensajes, sesiones y llamadas a herramientas | Estadísticas locales en `~/.claude` |
| **OpenAI · MiniMax · GLM** | Gasto o saldo de API *(opcional)* | Una clave de API en Ajustes |

Las sesiones se detectan automáticamente en Chrome, Arc, Brave, Edge, Firefox y Safari.

## Un recorrido rápido

**La barra de menús** muestra un número por cada servicio que elijas (los dos primeros por defecto). Para Claude es la sesión de 5 horas, el límite que decide si puedes seguir trabajando ahora mismo.

| Ves | Significa |
|---|---|
| `78%` | Vas bien |
| `83%` en naranja | Superaste tu umbral de aviso (80% por defecto) |
| `100%` en rojo | Límite alcanzado: el panel muestra cuándo vuelves |
| `78% ·` | La sesión va bien, pero un límite semanal está al máximo |

**Haz clic** para abrir el panel. La tarjeta superior siempre muestra el límite más cerca de cortarte; debajo, cada servicio con sus límites, tiempos de reinicio y una tendencia de 24 horas.

<table>
<tr>
<td width="50%"><img src="../../assets/screens/tour-states.png" alt="Panel que muestra un límite de Claude alcanzado, un límite semanal bajo y una cuenta de Cursor desconectada con un botón Reconectar"><br><b>Avisos que te dicen qué hacer</b>: cuándo vuelves, qué está bajo y una solución con un clic cuando estás desconectado.</td>
<td width="50%"><img src="../../assets/screens/tour-light.png" alt="El panel en modo claro"><br><b>Claro y oscuro</b>: sigue el aspecto de tu Mac, con barras que se vuelven naranjas y rojas al acercarte.</td>
</tr>
<tr>
<td><img src="../../assets/screens/tour-history.png" alt="Ventana de historial de uso con tarjetas de resumen y un gráfico de 24 horas"><br><b>Historial de uso</b>: tendencias de 24 horas, picos diarios y un calendario de actividad de 90 días.</td>
<td><img src="../../assets/screens/tour-settings.png" alt="Ventana de ajustes con una vista previa en vivo de la barra de menús"><br><b>Ajustes</b>: elige qué muestra la barra de menús, define tus umbrales de alerta y administra cuentas.</td>
</tr>
</table>

**Comparte tus límites**: copia, guarda o publica una imagen limpia en X con un clic:

<p align="center"><img src="../../assets/screens/share-card.png" width="600" alt="Tarjeta para compartir que muestra Claude 78%, ChatGPT 22%, Cursor 48% y Copilot 62%"></p>

**Widget de escritorio**: un widget nativo de WidgetKit para tu escritorio y el Centro de notificaciones, configurado por el instalador. Haz clic derecho en el escritorio → *Editar widgets* → busca "AI Quota".

<p align="center"><img src="../../assets/widget_info.gif" width="560" alt="Widget de escritorio"></p>

## Instalación

**Recomendado.** Instala en `~/.ai-quota-bar`, se inicia al iniciar sesión y se mantiene actualizado solo:

```bash
curl -fsSL https://raw.githubusercontent.com/yagcioglutoprak/AIQuotaBar/main/install.sh | bash
```

Busca el icono en tu barra de menús. En el primer inicio, una ventana de bienvenida muestra qué cuentas encontró.

**Requisitos:** macOS 12+, Python 3.10+ y un plan de pago en al menos uno de los servicios compatibles.

<details>
<summary><b>Otras formas de instalar</b></summary>

**Homebrew**
```bash
brew install yagcioglutoprak/aiquotabar/aiquotabar
aiquotabar &                      # actualiza luego con: brew upgrade aiquotabar
```

**Desde el código fuente**
```bash
git clone https://github.com/yagcioglutoprak/AIQuotaBar.git && cd AIQuotaBar
pip install -r requirements.txt
python3 claude_bar.py            # agrega --demo para probarlo con datos de ejemplo, sin cuentas
```
</details>

<details>
<summary><b>Desinstalar</b></summary>

```bash
launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/com.claudebar.plist 2>/dev/null
pkill -f claude_bar.py
rm -rf ~/.ai-quota-bar ~/Library/LaunchAgents/com.claudebar.plist \
       ~/.claude_bar_config.json ~/.claude_bar_history.json \
       "$HOME/Library/Application Support/AIQuotaBar"
rm -rf /Applications/AIQuotaBarHost.app      # el widget de escritorio, si está instalado
```
</details>

## Privacidad

- **Solo local.** Las cookies de sesión se leen desde tu navegador en tu Mac y se guardan solo en `~/.claude_bar_config.json`.
- **Peticiones directas.** Llama a los mismos endpoints de uso que usa la página de ajustes de cada proveedor, directo desde tu Mac. No hay servidor de AIQuotaBar, ni analíticas ni telemetría.
- **Un aviso de Llavero.** Chrome, Arc, Brave y Edge cifran las cookies con una clave guardada en el Llavero, así que macOS pregunta una vez: elige **Permitir siempre**. Firefox no necesita aviso.
- **Ligero.** El panel es HTML simple dibujado por el WebKit integrado en macOS, no Electron.

## Preguntas frecuentes

<details>
<summary><b>No encuentra mi cuenta</b></summary>

Inicia sesión en el servicio en tu navegador y luego abre **Ajustes → Cuentas → Detectar** (o haz clic en **Reconectar** en la tarjeta). Para Claude también puedes pegar una cookie manualmente en la misma página.
</details>

<details>
<summary><b>¿Qué significa la marca en cada barra?</b></summary>

Marca dónde irías si repartieras el límite de forma pareja a lo largo de su ventana. Si tu barra ya pasó la marca, lo estás usando más rápido que eso; el panel te dice cuándo ese ritmo te dejaría sin margen antes del reinicio.
</details>

<details>
<summary><b>No aparece nada en la barra de menús</b></summary>

Revisa el registro con `tail -50 ~/.claude_bar.log`. En una barra de menús muy llena, macOS puede ocultar iconos detrás del notch; prueba cerrar otra app de la barra de menús.
</details>

## ¿Por qué no revisar la página de ajustes?

| | AIQuotaBar | Páginas de ajustes del proveedor | Extensiones de navegador |
|---|---|---|---|
| Siempre visible | ✅ Barra de menús + widget | ❌ Abrir cada sitio | ⚠️ Solo insignia |
| Avisa antes de que te quedes sin margen | ✅ Umbrales + ritmo | ❌ | ⚠️ Depende |
| Todos los servicios en un solo lugar | ✅ | ❌ | ❌ |
| Se queda en tu Mac | ✅ | ✅ | ⚠️ Depende |

## Contribuir

**Lo que sigue:** apps de bandeja para Linux y Windows, múltiples cuentas de Claude, Gemini. Mira los [lanzamientos](https://github.com/yagcioglutoprak/AIQuotaBar/releases) para ver qué ya salió. Los PR son bienvenidos; abre primero un issue para cambios grandes. `python3 claude_bar.py --demo` ejecuta la app con datos de ejemplo, y `pip install -r requirements-dev.txt && python3 -m pytest` ejecuta la suite de pruebas (también funciona en Linux). Las notas de arquitectura están en [CLAUDE.md](../../CLAUDE.md).

<div align="center">

**Si AIQuotaBar te salvó de un límite sorpresa, una ⭐ ayuda a que otros desarrolladores lo encuentren.**

[![Star on GitHub](https://img.shields.io/github/stars/yagcioglutoprak/AIQuotaBar?style=social)](https://github.com/yagcioglutoprak/AIQuotaBar/stargazers)

</div>

---

Licencia MIT, ver [LICENSE](../../LICENSE). No afiliado con Anthropic, OpenAI, Anysphere (Cursor) ni GitHub. AIQuotaBar usa APIs no documentadas que pueden cambiar sin aviso.
