import streamlit as st

st.set_page_config(page_title="¡Invasión Zombie Real!", page_icon="🧟", layout="centered")

# Ocultar menús molestos de Streamlit para modo app nativa
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp { background-color: #06030c; }
    div.block-container { padding-top: 0rem; padding-bottom: 0rem; }
</style>
""", unsafe_allow_html=True)

# --- MOTOR DE JUEGO ACCIÓN REAL: ZOMBIES DIFERENTES CON GRUÑIDOS REALES ---
juego_html = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zombies Reales Matemáticos</title>
    <style>
        body {
            font-family: 'Arial Rounded MT Bold', sans-serif;
            background-color: #06020f;
            color: white;
            text-align: center;
            margin: 0;
            padding: 5px;
            overflow: hidden;
            user-select: none;
            -webkit-user-select: none;
        }

        .game-wrapper {
            max-width: 400px;
            margin: 0 auto;
            position: relative;
        }

        .btn-musica {
            background: rgba(255, 0, 127, 0.15);
            border: 2px solid #ff007f;
            color: #ff007f;
            padding: 5px 12px;
            border-radius: 30px;
            font-size: 11px;
            font-weight: bold;
            cursor: pointer;
            margin-bottom: 5px;
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }

        #pantalla-juego {
            background: linear-gradient(180deg, #0d061a 0%, #05020a 100%);
            border: 4px solid #00ff66;
            border-radius: 20px;
            box-shadow: 0 0 20px rgba(0, 255, 102, 0.4);
            display: block;
            margin: 0 auto;
        }

        .grid-lapidas {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 8px;
            margin-top: 10px;
        }

        .lapida-btn {
            background: linear-gradient(180deg, #3a3a3d 0%, #1c1c1e 100%);
            border: 3px solid #5a6578;
            border-radius: 12px 12px 5px 5px;
            padding: 12px 2px;
            cursor: pointer;
            box-shadow: 0 4px 0 #0f0f11;
            transition: all 0.05s ease;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .lapida-btn:active {
            transform: translateY(2px);
            box-shadow: 0 2px 0 #0f0f11;
        }
        .lapida-btn::before {
            content: "R.I.P";
            font-size: 8px;
            color: #5a6578;
            margin-bottom: 2px;
        }

        .txt-numero {
            color: #00ff66;
            font-size: 26px;
            font-weight: 900;
            text-shadow: 0 0 6px rgba(0,255,102,0.6);
        }

        .disparo-correcto { background: #00ff66 !important; border-color: white !important; }
        .disparo-correcto .txt-numero { color: black !important; text-shadow: none; }
        .disparo-incorrecto { background: #ff0055 !important; border-color: white !important; }
        .disparo-incorrecto .txt-numero { color: white !important; text-shadow: none; }

        .pantalla-modal {
            display: flex;
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(5, 2, 12, 0.98);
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
            padding: 15px 35px; font-size: 20px; font-weight: bold;
            border-radius: 15px; cursor: pointer; box-shadow: 0 0 20px #00ff66;
            text-transform: uppercase;
        }
    </style>
</head>
<body>

    <div id="pantalla-inicio" class="pantalla-modal">
        <div class="caja-terror">
            <h1 style="color: #00ff66; font-size: 32px; margin: 0 0 5px 0; text-shadow: 0 0 15px #00ff66; font-weight:900;">HORDA<br>ZOMBIE Real</h1>
            <p style="font-size: 13px; color: #ff007f; margin: 0 0 25px 0; letter-spacing:1px; text-transform:uppercase;">🧟 GRUÑIDOS Y ACCIÓN REAL 🧟</p>
            <button class="btn-play" onclick="comenzarJuego()">JUGAR AHORA 🎮</button>
        </div>
    </div>

    <div id="pantalla-fin" class="pantalla-modal" style="display: none;">
        <h1 style="color: #ff0055; font-size: 40px; margin: 0; text-shadow: 0 0 15px #ff0055;">⚰️ TE ATRAPARON</h1>
        <p style="font-size: 22px; margin: 20px 0; color:#fffb00;">Zombies Tumbados: <span id="final-puntos">0</span></p>
        <button class="btn-play" style="background:linear-gradient(180deg, #ff007f 0%, #b30059 100%); color:white; box-shadow:0 0 20px #ff007f;" onclick="reiniciarJuego()">🔄 OTRA VEZ</button>
    </div>

    <div class="game-wrapper">
        <button class="btn-musica" onclick="alternarMusica()">
            <span id="icono-musica">💀</span> <span id="txt-musica">Música: ON</span>
        </button>

        <canvas id="pantalla-juego" width="380" height="360"></canvas>

        <div class="grid-lapidas">
            <div class="lapida-btn" onclick="presionarRespuesta(0)">
                <div class="txt-numero" id="opt-0">?</div>
            </div>
            <div class="lapida-btn" onclick="presionarRespuesta(1)">
                <div class="txt-numero" id="opt-1">?</div>
            </div>
            <div class="lapida-btn" onclick="presionarRespuesta(2)">
                <div class="txt-numero" id="opt-2">?</div>
            </div>
            <div class="lapida-btn" onclick="presionarRespuesta(3)">
                <div class="txt-numero" id="opt-3">?</div>
            </div>
        </div>
    </div>

    <script>
        const canvas = document.getElementById('pantalla-juego');
        const ctx = canvas.getContext('2d');

        let puntos = 0;
        let vidas = 3;
        let juegoActivo = false;
        let listaZombies = [];
        let opcionesAbajo = [];
        let respuestaCorrectaGlobal = 0;
        let velocidadBase = 0.65;

        let musicaActiva = false;
        let notasInterval;
        let audioCtx;

        function inicializarAudio() {
            if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        }

        // --- SISTEMA DE AUDIO DIGITAL DE ULTRATUMBA (MÚSICA) ---
        function arrancarMelodiaUltratumba() {
            inicializarAudio();
            if (musicaActiva) return;
            musicaActiva = true;
            let notasTerror = [110.00, 116.54, 98.00, 104.82, 110.00, 130.81, 123.47, 87.31];
            let paso = 0;

            notasInterval = setInterval(() => {
                if (!musicaActiva) return;
                try {
                    let osc = audioCtx.createOscillator();
                    let gain = audioCtx.createGain();
                    osc.connect(gain); gain.connect(audioCtx.destination);
                    osc.type = 'triangle';
                    osc.frequency.setValueAtTime(notasTerror[paso], audioCtx.currentTime);
                    gain.gain.setValueAtTime(0.0, audioCtx.currentTime);
                    gain.gain.linearRampToValueAtTime(0.04, audioCtx.currentTime + 0.2);
                    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.7);
                    osc.start(); osc.stop(audioCtx.currentTime + 0.8);
                    paso = (paso + 1) % notasTerror.length;
                } catch(e) {}
            }, 750);
        }

        function alternarMusica() {
            if (musicaActiva) {
                musicaActiva = false;
                clearInterval(notasInterval);
                document.getElementById('icono-musica').innerText = "🔇";
                document.getElementById('txt-musica').innerText = "Música: OFF";
            } else {
                arrancarMelodiaUltratumba();
                document.getElementById('icono-musica').innerText = "💀";
                document.getElementById('txt-musica').innerText = "Música: ON";
            }
        }

        // --- EFECTOS DE SONIDO Y GRUÑIDOS REALES DE ZOMBIE ---
        function sonarEfecto(tipo) {
            inicializarAudio();
            if (audioCtx.state === 'suspended') audioCtx.resume();
            
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.connect(gain); gain.connect(audioCtx.destination);
            
            if (tipo === 'hit') {
                // Sonido de disparo acertado
                osc.type = 'sawtooth'; osc.frequency.setValueAtTime(580, audioCtx.currentTime);
                osc.frequency.exponentialRampToValueAtTime(120, audioCtx.currentTime + 0.12);
                gain.gain.setValueAtTime(0.1, audioCtx.currentTime); osc.start(); osc.stop(audioCtx.currentTime + 0.12);
            } else if (tipo === 'miss') {
                // Sonido de error o daño recibido
                osc.type = 'square'; osc.frequency.setValueAtTime(140, audioCtx.currentTime);
                osc.frequency.linearRampToValueAtTime(30, audioCtx.currentTime + 0.3);
                gain.gain.setValueAtTime(0.15, audioCtx.currentTime); osc.start(); osc.stop(audioCtx.currentTime + 0.3);
            } else if (tipo === 'grunido') {
                // CAMBIO PREMIUM: SINTETIZADOR DE GRUÑIDO ZOMBI REAL ("¡Bwuaaaagh!")
                osc.type = 'sawtooth';
                // Frecuencias ultra graves y moduladas
                let freqBase = 75 + Math.random() * 35;
                osc.frequency.setValueAtTime(freqBase, audioCtx.currentTime);
                osc.frequency.linearRampToValueAtTime(freqBase - 25, audioCtx.currentTime + 0.4);
                
                // Distorsión añadida con un segundo oscilador sutil
                let oscMod = audioCtx.createOscillator();
                let gainMod = audioCtx.createGain();
                oscMod.type = 'square';
                oscMod.frequency.setValueAtTime(30, audioCtx.currentTime);
                gainMod.gain.setValueAtTime(10, audioCtx.currentTime);
                oscMod.connect(osc.frequency); // Modulación de frecuencia cruzada para raspar la voz
                
                gain.gain.setValueAtTime(0.0, audioCtx.currentTime);
                gain.gain.linearRampToValueAtTime(0.14, audioCtx.currentTime + 0.1);
                gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.5);
                
                oscMod.start(); osc.start();
                oscMod.stop(audioCtx.currentTime + 0.5); osc.stop(audioCtx.currentTime + 0.5);
            }
        }

        // --- CLASE OBJETO: ZOMBIES COMPLETAMENTE DIFERENTES ---
        class Zombie {
            constructor(carril) {
                this.width = 50;
                this.height = 65;
                this.x = carril * 90 + 35;
                this.y = -70;
                this.factor = Math.floor(Math.random() * 10) + 1;
                this.operacion = `2 x ${this.factor}`;
                this.resultado = 2 * this.factor;
                this.velocidad = velocidadBase + Math.random() * 0.25;
                this.contadorPaso = Math.random() * 10;
                
                // VARIACIÓN PREMIUM: Modelos de Zombies únicos aleatorios
                this.tipoZombie = Math.floor(Math.random() * 3); // 0 = Pelo parado, 1 = Calvo uniojo, 2 = Punk con cresta
                this.colorCuerpo = ['#6e8576', '#52695d', '#84968a', '#44574c'][Math.floor(Math.random() * 4)];
                this.colorRopa = ['#87363c', '#283747', '#7d6608', '#117a65'][Math.floor(Math.random() * 4)];
            }

            actualizar() {
                this.y += this.velocidad;
                this.contadorPaso += 0.15;
                
                // Gruñen aleatoriamente mientras caminan para meter susto
                if (Math.random() < 0.004) {
                    sonarEfecto('grunido');
                }
            }

            dibujar() {
                ctx.save();
                ctx.translate(this.x, this.y);

                let balanceo = Math.sin(this.contadorPaso) * 0.09;
                ctx.rotate(balanceo);

                // Cuerpo base (Ropa de colores variados)
                ctx.fillStyle = this.colorRopa;
                ctx.strokeStyle = '#111';
                ctx.lineWidth = 2;
                ctx.fillRect(-15, -10, 30, 40);
                ctx.strokeRect(-15, -10, 30, 40);

                // Cabeza de zombi (Piel podrida)
                ctx.fillStyle = this.colorCuerpo;
                ctx.fillRect(-18, -35, 36, 26);
                ctx.strokeRect(-18, -35, 36, 26);

                // VARIACIONES DE CARA Y RASGOS (DIFERENTES EN SERIO)
                if (this.tipoZombie === 0) {
                    // Modelo 0: Dos ojos descascarados y pelo tieso
                    ctx.fillStyle = 'white';
                    ctx.beginPath(); ctx.arc(-7, -25, 5, 0, Math.PI*2); ctx.fill(); ctx.stroke();
                    ctx.beginPath(); ctx.arc(7, -24, 5, 0, Math.PI*2); ctx.fill(); ctx.stroke();
                    ctx.fillStyle = '#00ff66';
                    ctx.beginPath(); ctx.arc(-7, -25, 2, 0, Math.PI*2); ctx.fill();
                    ctx.beginPath(); ctx.arc(7, -24, 2, 0, Math.PI*2); ctx.fill();
                    // Pelo loco
                    ctx.path = stroke;
                    ctx.strokeStyle = '#283747'; ctx.lineWidth = 3;
                    ctx.beginPath(); ctx.moveTo(-10,-35); ctx.lineTo(-12,-43); ctx.moveTo(0,-35); ctx.lineTo(2,-45); ctx.stroke();
                } else if (this.tipoZombie === 1) {
                    // Modelo 1: Un solo OJO gigante en medio tipo cíclope mutante
                    ctx.fillStyle = '#ff3333';
                    ctx.beginPath(); ctx.arc(0, -25, 9, 0, Math.PI*2); ctx.fill(); ctx.stroke();
                    ctx.fillStyle = '#fffb00';
                    ctx.beginPath(); ctx.arc(0, -25, 3, 0, Math.PI*2); ctx.fill();
                    // Nariz rota negra
                    ctx.fillStyle = '#111'; ctx.fillRect(-2, -18, 4, 4);
                } else {
                    // Modelo 2: Cresta Punk morada neón y dientes de fuera
                    ctx.fillStyle = '#bc13fe';
                    ctx.fillRect(-4, -46, 8, 12); // Cresta punk
                    ctx.fillStyle = 'white';
                    ctx.beginPath(); ctx.arc(-6, -24, 4, 0, Math.PI*2); ctx.fill(); ctx.stroke();
                    ctx.beginPath(); ctx.arc(6, -24, 4, 0, Math.PI*2); ctx.fill(); ctx.stroke();
                    ctx.fillStyle = 'black'; ctx.fillRect(4, -25, 2, 2); ctx.fillRect(-4, -25, 2, 2);
                }

                // Brazos podridos estirados al frente
                ctx.fillStyle = this.colorCuerpo;
                ctx.fillRect(-24, -6, 9, 22); ctx.strokeRect(-24, -6, 9, 22);
                ctx.fillRect(15, -6, 9, 22); ctx.strokeRect(15, -6, 9, 22);

                // Mandíbula rota con sangre o colmillos
                ctx.fillStyle = '#2c0e0e'; ctx.fillRect(-10, -14, 20, 5);

                // LETRERO FLOTANTE DE LA TABLA MATEMÁTICA
                ctx.rotate(-balanceo);
                ctx.fillStyle = 'rgba(10, 5, 20, 0.95)';
                ctx.strokeStyle = '#fffb00';
                ctx.lineWidth = 2;
                ctx.fillRect(-35, -62, 70, 22);
                ctx.strokeRect(-35, -62, 70, 22);

                ctx.fillStyle = '#fffb00';
                ctx.font = 'bold 13px Arial';
                ctx.textAlign = 'center';
                ctx.fillText(this.operacion, 0, -46);

                ctx.restore();
            }
        }

        function generarOpcionesDeDisparo() {
            if (listaZombies.length === 0) return;
            
            let objetivo = listaZombies[0];
            respuestaCorrectaGlobal = objetivo.resultado;

            let falsos = new Set();
            while(falsos.size < 3) {
                let f = (Math.floor(Math.random() * 10) + 1) * 2;
                if (f !== respuestaCorrectaGlobal) falsos.add(f);
            }
            opcionesAbajo = Array.from(falsos);
            opcionesAbajo.push(respuestaCorrectaGlobal);
            opcionesAbajo.sort(() => Math.random() - 0.5);

            for(let i=0; i<4; i++) {
                document.getElementById(`opt-${i}`).innerText = opcionesAbajo[i];
            }
        }

        let spawnInterval;

        function spawnZombie() {
            if (!juegoActivo) return;
            let carrilOcupado = Math.floor(Math.random() * 4);
            listaZombies.push(new Zombie(carrilOcupado));
            
            // Cada vez que aparece un zombi nuevo, suelta un crujido real
            sonarEfecto('grunido');
            
            if (opcionesAbajo.length === 0) {
                generarOpcionesDeDisparo();
            }
        }

        function actualizarCuadro() {
            if (!juegoActivo) return;

            ctx.clearRect(0, 0, canvas.width, canvas.height);

            // Línea roja límite
            ctx.strokeStyle = 'rgba(255, 0, 85, 0.4)';
            ctx.lineWidth = 4;
            ctx.beginPath(); ctx.moveTo(0, 310); ctx.lineTo(canvas.width, 310); ctx.stroke();

            // Marcadores
            ctx.fillStyle = 'rgba(255, 255, 255, 0.8)';
            ctx.font = '14px Arial';
            ctx.textAlign = 'left';
            ctx.fillText(`🧟 Horda: ${puntos/10}`, 15, 25);
            ctx.textAlign = 'right';
            ctx.fillText(`❤️ Vidas: ${"❤️".repeat(vidas)}`, canvas.width - 15, 25);

            for (let i = listaZombies.length - 1; i >= 0; i--) {
                let z = listaZombies[i];
                z.actualizar();
                z.dibujar();

                if (z.y >= 310) {
                    listaZombies.splice(i, 1);
                    vidas--;
                    sonarEfecto('miss');
                    generarOpcionesDeDisparo();

                    if (vidas <= 0) {
                        juegoActivo = false;
                        clearInterval(spawnInterval);
                        document.getElementById('final-puntos').innerText = puntos;
                        document.getElementById('pantalla-fin').style.display = 'flex';
                    }
                }
            }

            requestAnimationFrame(actualizarCuadro);
        }

        function presionarRespuesta(id) {
            if (!juegoActivo || listaZombies.length === 0) return;
            let btn = document.getElementsByClassName('lapida-btn')[id];

            if (opcionesAbajo[id] === respuestaCorrectaGlobal) {
                listaZombies.shift();
                puntos += 10;
                sonarEfecto('hit');
                btn.classList.add('disparo-correcto');
                setTimeout(() => btn.classList.remove('disparo-correcto'), 120);

                velocidadBase += 0.025;
                generarOpcionesDeDisparo();
            } else {
                sonarEfecto('miss');
                btn.classList.add('disparo-incorrecto');
                setTimeout(() => btn.classList.remove('disparo-incorrecto'), 200);
            }
        }

        function comenzarJuego() {
            document.getElementById('pantalla-inicio').style.display = 'none';
            juegoActivo = true;
            puntos = 0; vidas = 3; velocidadBase = 0.65;
            listaZombies = []; opcionesAbajo = [];
            
            spawnZombie();
            clearInterval(spawnInterval);
            spawnInterval = setInterval(spawnZombie, 3400); // Aparecen más rápido ahora

            arrancarMelodiaUltratumba();
            requestAnimationFrame(actualizarCuadro);
        }

        function reiniciarJuego() {
            document.getElementById('pantalla-fin').style.display = 'none';
            juegoActivo = true; puntos = 0; vidas = 3; velocidadBase = 0.65;
            listaZombies = []; opcionesAbajo = [];
            spawnZombie();
            clearInterval(spawnInterval);
            spawnInterval = setInterval(spawnZombie, 3400);
            generarOpcionesDeDisparo();
            requestAnimationFrame(actualizarCuadro);
        }
    </script>
</body>
</html>
"""

st.components.v1.html(juego_html, height=660, scrolling=False)
