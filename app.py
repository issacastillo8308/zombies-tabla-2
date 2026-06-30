import streamlit as st

st.set_page_config(page_title="¡Zombies Matemáticos!", page_icon="🧟", layout="centered")

# Ocultar menús para modo app nativa
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp { background-color: #06030c; }
    div.block-container { padding-top: 0rem; padding-bottom: 0rem; }
</style>
""", unsafe_allow_html=True)

# --- JUEGO DE ZOMBIES CON MÚSICA DE ULTRATUMBA INCORPORADA ---
juego_html = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zombies de la Tabla del 2</title>
    <style>
        body {
            font-family: 'Arial Rounded MT Bold', sans-serif;
            background-color: #06020f;
            background-image: 
                radial-gradient(circle at 50% 30%, rgba(106, 13, 173, 0.2) 0%, transparent 70%),
                linear-gradient(rgba(0, 255, 102, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 255, 102, 0.03) 1px, transparent 1px);
            background-size: 100% 100%, 40px 40px, 40px 40px;
            color: white;
            text-align: center;
            margin: 0;
            padding: 8px;
            overflow: hidden;
            user-select: none;
            -webkit-user-select: none;
        }

        .game-wrapper {
            max-width: 400px;
            margin: 0 auto;
        }

        /* Botón de control de Música de Ultratumba */
        .btn-musica {
            background: rgba(255, 0, 127, 0.15);
            border: 2px solid #ff007f;
            color: #ff007f;
            padding: 6px 12px;
            border-radius: 30px;
            font-size: 11px;
            font-weight: bold;
            cursor: pointer;
            margin-bottom: 10px;
            display: inline-flex;
            align-items: center;
            gap: 5px;
            text-transform: uppercase;
            box-shadow: 0 0 10px rgba(255, 0, 127, 0.2);
            animation: pulseMusica 2s infinite alternate;
        }
        @keyframes pulseMusica {
            0% { box-shadow: 0 0 5px rgba(255, 0, 127, 0.2); }
            100% { box-shadow: 0 0 15px rgba(255, 0, 127, 0.6); }
        }

        .tablero-terror {
            background: rgba(14, 7, 28, 0.9);
            border: 3px solid #00ff66;
            border-radius: 20px;
            padding: 10px;
            margin-bottom: 15px;
            box-shadow: 0 0 15px #00ff66;
        }
        .stats-bar {
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            color: #ff007f;
            text-transform: uppercase;
        }
        .operacion-titulo {
            font-size: 46px;
            color: #fffb00;
            margin: 8px 0 0 0;
            font-weight: 900;
            text-shadow: 0 0 15px #fffb00;
        }

        .zona-zombie {
            height: 140px;
            display: flex;
            justify-content: center;
            align-items: center;
            position: relative;
            margin-bottom: 15px;
        }
        .zombie-avatar {
            width: 110px;
            height: 110px;
            animation: zombieFlota 1.8s infinite ease-in-out alternate;
        }
        @keyframes zombieFlota {
            0% { transform: translateY(0) rotate(-2deg); }
            100% { transform: translateY(-10px) rotate(3deg); }
        }

        .grid-lapidas {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
        }

        .lapida-btn {
            background: linear-gradient(180deg, #2d2d30 0%, #1a1a1c 100%);
            border: 3px solid #4a5568;
            border-radius: 18px 18px 10px 10px;
            padding: 20px 5px;
            cursor: pointer;
            box-shadow: 0 6px 0 #0f0f11, 0 10px 15px rgba(0,0,0,0.5);
            transition: all 0.05s ease;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .lapida-btn:active {
            transform: translateY(4px);
            box-shadow: 0 2px 0 #0f0f11;
        }
        .lapida-btn::before {
            content: "R.I.P";
            font-size: 9px;
            color: #4a5568;
            margin-bottom: 4px;
        }

        .txt-numero {
            color: #00ff66;
            font-size: 32px;
            font-weight: 900;
            text-shadow: 0 0 8px rgba(0,255,102,0.6);
        }

        .disparo-correcto { 
            background: linear-gradient(180deg, #00ff66 0%, #00993d 100%) !important; 
            border-color: #ffffff !important;
            box-shadow: 0 0 25px #00ff66 !important; 
        }
        .disparo-correcto .txt-numero { color: white !important; }

        .disparo-incorrecto { 
            background: linear-gradient(180deg, #ff0055 0%, #990033 100%) !important; 
            border-color: #ffffff !important;
            box-shadow: 0 0 25px #ff0055 !important; 
        }
        .disparo-incorrecto .txt-numero { color: white !important; }

        .fb-container {
            margin-top: 22px;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .btn-fb-sigueme {
            display: inline-flex;
            align-items: center;
            background: #1877f2;
            color: white !important;
            text-decoration: none;
            padding: 10px 20px;
            border-radius: 50px;
            font-size: 13px;
            font-weight: bold;
            text-transform: uppercase;
            border: 2px solid white;
        }

        .pantalla-modal {
            display: flex;
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(5, 2, 12, 0.99);
            z-index: 100;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        .caja-terror {
            border: 3px solid #ff007f;
            padding: 30px 20px;
            border-radius: 25px;
            background: rgba(15, 6, 31, 0.9);
            box-shadow: 0 0 25px #ff007f;
            max-width: 320px;
        }
        .btn-play {
            background: linear-gradient(180deg, #00ff66 0%, #00b33c 100%);
            color: black; border: 2px solid white;
            padding: 15px 35px; font-size: 22px; font-weight: bold;
            border-radius: 15px; cursor: pointer; box-shadow: 0 0 20px #00ff66;
            text-transform: uppercase;
        }
    </style>
</head>
<body>

    <div id="pantalla-inicio" class="pantalla-modal">
        <div class="caja-terror">
            <h1 style="color: #00ff66; font-size: 34px; margin: 0 0 5px 0; text-shadow: 0 0 15px #00ff66; font-weight:900;">ZOMBIES VS<br>CEREBROS</h1>
            <p style="font-size: 14px; color: #ff007f; margin: 0 0 25px 0; letter-spacing:1px; text-transform:uppercase;">🔥 LA TABLA DEL 2 🔥</p>
            <button class="btn-play" onclick="comenzarJuego()">JUGAR AHORA 🧟‍♂️</button>
        </div>
    </div>

    <div id="pantalla-fin" class="pantalla-modal" style="display: none;">
        <h1 style="color: #ff0055; font-size: 40px; margin: 0; text-shadow: 0 0 15px #ff0055;">⚰️ GAME OVER</h1>
        <p style="font-size: 24px; margin: 20px 0; color:#fffb00;">Zombies Derrotados: <span id="final-puntos">0</span></p>
        <button class="btn-play" style="background:linear-gradient(180deg, #ff007f 0%, #b30059 100%); color:white; box-shadow:0 0 20px #ff007f;" onclick="reiniciarJuego()">🔄 REINTENTAR</button>
    </div>

    <div class="game-wrapper">
        <button class="btn-musica" onclick="alternarMusica()">
            <span id="icono-musica">🎵</span> <span id="txt-musica">Música de Ultratumba: ON</span>
        </button>

        <div class="tablero-terror">
            <div class="stats-bar">
                <div>💥 Puntos: <b id="puntos" style="color:white;">0</b></div>
                <div>💚 Racha: <b id="racha" style="color:white;">0</b></div>
            </div>
            <p class="operacion-titulo" id="operacion-texto">2 x 5</p>
        </div>

        <div class="zona-zombie">
            <div class="zombie-avatar" id="zombie-svg"></div>
        </div>

        <div class="grid-lapidas">
            <div class="lapida-btn" onclick="dispararLapida(0)">
                <div class="txt-numero" id="opt-0">?</div>
            </div>
            <div class="lapida-btn" onclick="dispararLapida(1)">
                <div class="txt-numero" id="opt-01">?</div>
            </div>
            <div class="lapida-btn" onclick="dispararLapida(2)">
                <div class="txt-numero" id="opt-2">?</div>
            </div>
            <div class="lapida-btn" onclick="dispararLapida(3)">
                <div class="txt-numero" id="opt-3">?</div>
            </div>
        </div>

        <div class="fb-container">
            <a href="https://www.facebook.com/share/1F44VdrjnF/" target="_blank" class="btn-fb-sigueme">
                <svg style="width:18px; height:18px; fill:white; margin-right:8px;" viewBox="0 0 24 24"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
                Profa. Issa Castillo <span style="color:#00ffcc; margin-left:5px;">¡Sígueme! 👍</span>
            </a>
        </div>
    </div>

    <script>
        let puntos = 0, racha = 0, respuestaCorrecta = 0, opciones = [], juegoActivo = false;
        let musicaActiva = false, notasInterval, audioCtx;

        function pintarZombieSVG(colorOjos) {
            const ojos = colorOjos || '#00ff66';
            const svg = `
                <svg viewBox="0 0 100 100" style="width:100%; height:100%;">
                    <circle cx="20" cy="50" r="8" fill="#5b7065" stroke="#111" stroke-width="2"/>
                    <circle cx="80" cy="50" r="8" fill="#5b7065" stroke="#111" stroke-width="2"/>
                    <rect x="24" y="20" width="52" height="55" rx="12" fill="#728c7d" stroke="#111" stroke-width="3"/>
                    <path d="M 35 20 L 32 10 L 42 20 M 50 20 L 50 8 L 56 20 M 65 20 L 70 11 L 61 20" stroke="#2c3e50" stroke-width="3" stroke-linecap="round"/>
                    <circle cx="40" cy="42" r="10" fill="white" stroke="#111" stroke-width="2"/>
                    <circle cx="40" cy="42" r="4" fill="${ojos}"/>
                    <circle cx="60" cy="45" r="12" fill="white" stroke="#111" stroke-width="2"/>
                    <circle cx="60" cy="45" r="5" fill="${ojos}"/>
                    <path d="M 30 32 L 48 36 M 70 34 L 54 38" stroke="#111" stroke-width="4" stroke-linecap="round"/>
                    <path d="M 48 50 L 46 56 L 52 54" fill="none" stroke="#2c3e50" stroke-width="3"/>
                    <rect x="38" y="60" width="24" height="8" rx="4" fill="#3a1111" stroke="#111" stroke-width="2"/>
                    <path d="M 42 60 L 44 64 L 46 60 M 54 60 L 56 65 L 58 60" fill="white"/>
                </svg>
            `;
            document.getElementById('zombie-svg').innerHTML = svg;
        }

        // --- SISTEMA DE AUDIO DE ULTRATUMBA ---
        function inicializarAudio() {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }
        }

        function arrancarMelodiaUltratumba() {
            inicializarAudio();
            if (musicaActiva) return;
            musicaActiva = true;
            
            // Secuencia infinita de notas espeluznantes bajas estilo órgano viejo
            let notasTerror = [110.00, 116.54, 98.00, 104.82, 110.00, 130.81, 123.47, 87.31];
            let paso = 0;

            notasInterval = setInterval(() => {
                if (!musicaActiva) return;
                try {
                    let osc = audioCtx.createOscillator();
                    let gain = audioCtx.createGain();
                    osc.connect(gain);
                    gain.connect(audioCtx.destination);
                    
                    osc.type = 'triangle'; // Onda suave pero profunda de terror
                    osc.frequency.setValueAtTime(notasTerror[paso], audioCtx.currentTime);
                    
                    gain.gain.setValueAtTime(0.0, audioCtx.currentTime);
                    gain.gain.linearRampToValueAtTime(0.06, audioCtx.currentTime + 0.2); // Volumen bajo y misterioso
                    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.7);
                    
                    osc.start();
                    osc.stop(audioCtx.currentTime + 0.8);
                    
                    paso = (paso + 1) % notasTerror.length;
                } catch(e) {}
            }, 750);
        }

        function alternarMusica() {
            if (musicaActiva) {
                musicaActiva = false;
                clearInterval(notasInterval);
                document.getElementById('icono-musica').innerText = "🔇";
                document.getElementById('txt-musica').innerText = "Música: APAGADA";
            } else {
                arrancarMelodiaUltratumba();
                document.getElementById('icono-musica').innerText = "💀";
                document.getElementById('txt-musica').innerText = "Música de Ultratumba: ON";
            }
        }

        function sonarEfecto(tipo) {
            inicializarAudio();
            if (audioCtx.state === 'suspended') audioCtx.resume();
            const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
            osc.connect(gain); gain.connect(audioCtx.destination);
            
            if (tipo === 'hit') {
                osc.type = 'sawtooth'; osc.frequency.setValueAtTime(600, audioCtx.currentTime);
                osc.frequency.exponentialRampToValueAtTime(100, audioCtx.currentTime + 0.15);
                gain.gain.setValueAtTime(0.12, audioCtx.currentTime); osc.start(); osc.stop(audioCtx.currentTime + 0.15);
            } else {
                osc.type = 'square'; osc.frequency.setValueAtTime(150, audioCtx.currentTime);
                osc.frequency.linearRampToValueAtTime(30, audioCtx.currentTime + 0.25);
                gain.gain.setValueAtTime(0.18, audioCtx.currentTime); osc.start(); osc.stop(audioCtx.currentTime + 0.25);
            }
        }

        function generarReto() {
            let factor = Math.floor(Math.random() * 10) + 1;
            respuestaCorrecta = 2 * factor;
            document.getElementById('operacion-texto').innerText = `2 x ${factor}`;

            let falsos = new Set();
            while(falsos.size < 3) {
                let f = (Math.floor(Math.random() * 10) + 1) * 2;
                if (f !== respuestaCorrecta) falsos.add(f);
            }
            opciones = Array.from(falsos); opciones.push(respuestaCorrecta);
            opciones.sort(() => Math.random() - 0.5);

            document.getElementById('opt-0').innerText = opciones[0];
            document.getElementById('opt-01').innerText = opciones[1];
            document.getElementById('opt-2').innerText = opciones[2];
            document.getElementById('opt-3').innerText = opciones[3];
            pintarZombieSVG('#00ff66');
        }

        function comenzarJuego() {
            document.getElementById('pantalla-inicio').style.display = 'none';
            juegoActive = true;
            puntos = 0; racha = 0;
            generarReto();
            arrancarMelodiaUltratumba(); // Inicia la música de terror en cuanto juegan
        }

        let juegoActive = true;

        function dispararLapida(id) {
            if (!juegoActive) return;
            let tarjeta = document.getElementsByClassName('lapida-btn')[id];

            if (opciones[id] === respuestaCorrecta) {
                puntos += 10; racha++;
                document.getElementById('puntos').innerText = puntos;
                document.getElementById('racha').innerText = racha;
                sonarEfecto('hit');
                pintarZombieSVG('#fffb00');
                tarjeta.classList.add('disparo-correcto');
                setTimeout(() => { tarjeta.classList.remove('disparo-correcto'); generarReto(); }, 150);
            } else {
                racha = 0;
                document.getElementById('racha').innerText = racha;
                sonarEfecto('miss');
                pintarZombieSVG('#ff0055');
                tarjeta.classList.add('disparo-incorrecto');
                setTimeout(() => { 
                    tarjeta.classList.remove('disparo-incorrecto'); 
                    juegoActive = false;
                    document.getElementById('final-puntos').innerText = puntos;
                    document.getElementById('pantalla-fin').style.display = 'flex';
                }, 250);
            }
        }

        function reiniciarJuego() {
            document.getElementById('pantalla-fin').style.display = 'none';
            juegoActive = true; puntos = 0; racha = 0;
            document.getElementById('puntos').innerText = puntos;
            document.getElementById('racha').innerText = racha;
            generarReto();
        }

        pintarZombieSVG();
    </script>
</body>
</html>
"""

st.components.v1.html(juego_html, height=660, scrolling=False)
