"""Ilustrações de "Além da engenharia": seis cenas de fim de tarde, na mesma luz da foto."""


def _cena(nome, ceu, chao, corpo):
    a, b, c = ceu
    return (f'<svg viewBox="0 0 480 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><defs><linearGradient id="ceu-{nome}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/><stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect width="480" height="300" fill="url(#ceu-{nome})"/>{chao}{corpo}</svg>')


_N, _N2, _O, _A, _C = "#0d1830", "#1b2d4f", "#f97316", "#fbbf24", "#ffe9c2"


def _livros():
    cores = [_O, "#3d6ea8", _A, "#7c3f2a", "#5aa0e6", _C, "#a34a1c", "#28497a"]
    est = "".join(f'<rect x="{286 + i * 20}" y="{196 - (i * 7) % 26}" width="17" height="{70 + (i * 7) % 26}" rx="2" fill="{cores[i]}"/>' for i in range(8))
    return _cena("livros", ("#0f1c3a", "#5b3a5a", "#f08a3c"), '<circle cx="330" cy="96" r="42" fill="#ffd27a"/><path d="M0 190L90 130L170 184L250 120L360 186L480 132V300H0Z" fill="#2a2a4e"/>',
        '<ellipse cx="330" cy="96" rx="76" ry="14" fill="none" stroke="#ffe9c2" stroke-width="3" transform="rotate(-16 330 96)"/>'
        f'<rect y="266" width="480" height="34" fill="{_N}"/>{est}'
        '<path d="M36 252c34-20 70-18 100 0 30-18 66-20 100 0V152c-34-18-70-18-100 0-30-18-66-18-100 0z" fill="#fff4dd"/><path d="M136 152v100" stroke="#d9a86a" stroke-width="3"/>'
        '<path d="M54 176c20-9 42-9 64 1M54 194c20-9 42-9 64 1M54 212c20-9 42-9 64 1M154 177c22-10 44-10 64-1M154 195c22-10 44-10 64-1" fill="none" stroke="#b98d5d" stroke-width="3"/>'
        '<path d="M214 204L262 96c14 6 20 14 22 26L226 210l-14 8z" fill="#f97316"/><path d="M214 204l12 6-14 8z" fill="#0d1830"/>')


def _musica():
    br = "".join(f'<path d="M{34 + i * 32} 214h30v70h-30z" fill="#fff4dd"/>' for i in range(13))
    pr = "".join(f'<path d="M{55 + i * 32} 214h19v42h-19z" fill="{_N}"/>' for i in range(12) if i % 7 not in (2, 6))
    return _cena("musica", ("#1a1638", "#7a3350", "#f2803a"), '<circle cx="118" cy="112" r="52" fill="#ffc873"/><path d="M0 176c80-26 150-18 230 4s170 12 250-14v134H0z" fill="#3a2146"/>',
        '<g transform="translate(330 128) rotate(24)"><path d="M-46 38c-20 34 6 66 46 66s66-32 46-66c-12-20-8-30-12-46-6-24-62-24-68 0-4 16 0 26-12 46z" fill="#c2622a"/><path d="M-36 42c-14 26 6 50 36 50s50-24 36-50" fill="none" stroke="#e98b45" stroke-width="4"/><circle cy="32" r="17" fill="#2a1420"/><path d="M-7-150h14V26H-7z" fill="#4a2620"/><path d="M-11-176h22v30h-22z" fill="#2a1420"/><path d="M-3-146V74M3-146V74" stroke="#ffe9c2" stroke-width="1.4"/><path d="M-20 74h40v6h-40z" fill="#2a1420"/></g>'
        f'<rect x="22" y="200" width="440" height="100" rx="10" fill="{_N}"/>{br}{pr}'
        '<g fill="#ffe9c2"><path d="M196 58v46h-4V70l-30 8v36h-4V66z"/><ellipse cx="185" cy="104" rx="11" ry="8"/><ellipse cx="151" cy="114" rx="11" ry="8"/></g>')


def _esportes():
    return _cena("esportes", ("#14213f", "#8a3f36", "#ee8437"), '<path d="M0 0h480v210H0z" fill="#0d1830" opacity=".25"/><path d="M30 40h120v120H30zM330 40h120v120H330z" fill="#ffc873" opacity=".85"/><path d="M90 40v120M30 100h120M390 40v120M330 100h120" stroke="#5b2f33" stroke-width="6"/><path d="M0 232h480v68H0z" fill="#1c1a30"/>',
        '<path d="M240 0v36M240 36l-22 26M240 36l22 26" stroke="#d6c3ae" stroke-width="4" fill="none"/><rect x="204" y="60" width="72" height="172" rx="20" fill="#c2461c"/><path d="M204 96h72M204 196h72" stroke="#7a2810" stroke-width="5"/><path d="M216 76c-4 40-4 90 0 140" stroke="#ef7a40" stroke-width="7" fill="none" stroke-linecap="round"/>'
        '<g><path d="M306 134c-22-4-36 8-36 24s14 26 34 24l36-4v-42z" fill="#fbbf24"/><path d="M300 134c2-12 18-14 24-4l2 12" fill="#e79c10"/><path d="M338 134h20v46h-20z" fill="#fff4dd"/></g>'
        '<path d="M64 262h150" stroke="#cbd5e1" stroke-width="7"/><path d="M50 236h16v52H50zM36 246h14v32H36zM212 236h16v52h-16zM228 246h14v32h-14z" fill="#5aa0e6"/><path d="M50 236h5v52h-5zM212 236h5v52h-5z" fill="#a9d0f7"/>'
        '<circle cx="396" cy="258" r="25" fill="#0d1830"/><path d="M382 236c0-24 28-24 28 0" fill="none" stroke="#0d1830" stroke-width="8"/><circle cx="388" cy="250" r="6" fill="#3d5b8c"/>')


def _idiomas():
    b = lambda x, y, w, t, f, tf, r: f'<g><path d="M{x} {y}h{w}a12 12 0 0 1 12 12v26a12 12 0 0 1-12 12h-{w}a12 12 0 0 1-12-12v-26a12 12 0 0 1 12-12z" fill="{f}"/><path d="M{r} {y + 48}h22l-16 18z" fill="{f}"/><text x="{x + w / 2}" y="{y + 32}" fill="{tf}">{t}</text></g>'
    return _cena("idiomas", ("#12305c", "#6b5a86", "#f7a35a"), '<circle cx="250" cy="196" r="46" fill="#ffdc94"/><path d="M0 214h480v86H0z" fill="#2b3a66"/>',
        # Londres, Paris, Roma em silhueta
        '<g fill="#1a2547"><path d="M52 236V120h30v116zM48 120h38l-4-16H52zM56 104l11-34 11 34z"/><path d="M196 236c18-40 26-92 28-150h8c2 58 10 110 28 150h-20c-4-12-22-12-26 0z"/><path d="M332 236v-62c0-26 28-42 62-42s62 16 62 42v62z"/></g><circle cx="67" cy="134" r="9" fill="#ffdc94"/><path d="M212 178h32M206 206h44" stroke="#ffdc94" stroke-width="3" opacity=".6"/>'
        '<g fill="#ffdc94" opacity=".85"><path d="M346 226v-20a9 9 0 0 1 18 0v20zM374 226v-20a9 9 0 0 1 18 0v20zM402 226v-20a9 9 0 0 1 18 0v20zM430 226v-20a9 9 0 0 1 18 0v20zM352 186v-12a8 8 0 0 1 16 0v12zM386 186v-16a8 8 0 0 1 16 0v16zM420 186v-12a8 8 0 0 1 16 0v12z"/></g><path d="M0 236h480v64H0z" fill="#0d1830"/><path d="M20 262h140M210 276h110M360 260h90" stroke="#3d5b8c" stroke-width="4" stroke-linecap="round"/>'
        + b(110, 32, 72, "Hello", _O, "#1a0d02", 120) + b(268, 26, 96, "Bonjour", "#fff4dd", _N, 300) + b(290, 252 - 160, 56, "Ciao", "#5aa0e6", _N, 316))


def _tecnologia():
    return _cena("tecnologia", ("#0d1a38", "#33406e", "#d97a45"), '<path d="M300 30h140v120H300z" fill="#f4a259"/><circle cx="372" cy="104" r="26" fill="#ffe0a0"/><path d="M300 150v-26l26-16 30 22 30-26 54 34v12z" fill="#51355c"/><path d="M370 30v120M300 90h140" stroke="#1a2547" stroke-width="6"/><path d="M294 24h152v132H294z" fill="none" stroke="#1a2547" stroke-width="10"/><path d="M0 238h480v62H0z" fill="#5a3426"/><path d="M0 238h480v8H0z" fill="#8a5233"/>',
        '<rect x="42" y="66" width="216" height="140" rx="10" fill="#0a1224"/><rect x="52" y="76" width="196" height="120" rx="4" fill="#14264a"/><path d="M134 206h32v26h-32zM106 230h88v9h-88z" fill="#0a1224"/>'
        '<g stroke-width="6" stroke-linecap="round" fill="none"><path d="M66 94h44" stroke="#f97316"/><path d="M118 94h64" stroke="#5aa0e6"/><path d="M80 112h70M80 130h38" stroke="#cbd5e1"/><path d="M126 130h54" stroke="#fbbf24"/><path d="M80 148h88" stroke="#5aa0e6"/><path d="M66 166h30" stroke="#f97316"/><path d="M66 182h58" stroke="#cbd5e1"/></g>'
        '<path d="M78 252h140l12 20H66z" fill="#26355a"/><path d="M84 258h128M80 265h136" stroke="#5b7bb0" stroke-width="3" stroke-dasharray="9 4"/>'
        '<rect x="292" y="196" width="112" height="62" rx="5" fill="#0f766e"/><rect x="316" y="210" width="40" height="32" rx="3" fill="#0a1224"/><path d="M300 202h96M300 252h96" stroke="#fbbf24" stroke-width="4" stroke-dasharray="4 5"/><circle cx="380" cy="218" r="5" fill="#fde68a"/><circle cx="380" cy="234" r="5" fill="#f97316"/><path d="M292 226c-30 0-34 30-62 34" stroke="#f97316" stroke-width="4" fill="none"/>'
        '<path d="M424 214h34v28c0 12-34 12-34 0zM458 220c14 0 14 16 0 16" fill="#fff4dd" stroke="#fff4dd" stroke-width="3"/>')


def _jogos():
    est = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((50, 40, 2), (120, 74, 1.6), (190, 30, 2), (260, 62, 1.6), (430, 42, 2), (392, 92, 1.5), (30, 110, 1.6)))
    return _cena("jogos", ("#0b1230", "#38346e", "#c96b55"), f'<g fill="#ffe9c2">{est}</g><circle cx="342" cy="78" r="36" fill="#ffd89a"/><path d="M0 206L70 146L134 196L210 126L300 204L380 158L480 210V300H0Z" fill="#231f4a"/>',
        '<path d="M194 198v-58h10v-14h10v14h14v-34l16-22 16 22v34h14v-14h10v14h10v58z" fill="#11183a"/><path d="M238 198v-20a7 7 0 0 1 14 0v20zM240 128h9v14h-9zM206 156h7v10h-7zM276 156h7v10h-7z" fill="#fbbf24"/>'
        '<path d="M0 300V232c70-22 120-22 190-10s180 14 290-8v86z" fill="#0d1330"/><path d="M232 210c-30 22 48 28 12 52-20 14-60 16-70 38" fill="none" stroke="#fbbf24" stroke-width="5" stroke-dasharray="9 9" stroke-linecap="round"/>'
        '<g transform="translate(94 210)"><path d="M0 0c0-20-24-20-24 0 0 14 12 26 12 26S0 14 0 0z" fill="#f97316"/><circle cx="-12" cy="-1" r="5" fill="#0d1330"/></g>'
        '<g transform="translate(372 244)"><path d="M-52-24H52c28 0 38 26 38 44 0 16-16 18-26 6l-10-12h-108l-10 12c-10 12-26 10-26-6 0-18 10-44 38-44z" fill="#2f4a86"/><path d="M-52-24H52c12 0 20 5 26 12H-78c6-7 14-12 26-12z" fill="#4a6db4"/><path d="M-46-12v24M-58 0h24" stroke="#ffe9c2" stroke-width="7" stroke-linecap="round"/><circle cx="38" cy="-6" r="6" fill="#fbbf24"/><circle cx="54" cy="6" r="6" fill="#f97316"/></g>')


ILUSTRACOES = dict(livros=_livros(), musica=_musica(), esportes=_esportes(), idiomas=_idiomas(), tecnologia=_tecnologia(), jogos=_jogos())
