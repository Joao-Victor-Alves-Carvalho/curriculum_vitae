"""Ilustrações em SVG dos cards de "Além da engenharia" (cores vêm do CSS)."""
_A = '<svg viewBox="0 0 320 150" aria-hidden="true" focusable="false">'
ILUSTRACOES = {
    "livros": _A + '''
<circle class="f2" cx="222" cy="52" r="26"/><ellipse class="l1" cx="222" cy="52" rx="46" ry="11" transform="rotate(-18 222 52)"/>
<circle class="f1" cx="268" cy="30" r="4"/><circle class="f3" cx="172" cy="28" r="2.5"/><circle class="f3" cx="290" cy="74" r="2.5"/><circle class="f3" cx="140" cy="48" r="2"/>
<rect class="f3" x="52" y="112" width="126" height="18" rx="3"/><rect class="f1" x="62" y="92" width="110" height="18" rx="3"/><rect class="f2" x="48" y="72" width="104" height="18" rx="3"/>
<path class="l2" d="M64 81h34M78 101h30M68 121h42"/><path class="l1" d="M200 130c14-9 30-9 42 0 12-9 28-9 42 0v-22c-14-9-30-9-42 0-12-9-28-9-42 0zM242 108v22"/></svg>''',
    "musica": _A + '''
<path class="l1" d="M30 44h8l5-18 8 40 8-56 9 62 8-44 7 28 6-12h22"/>
<rect class="f3" x="40" y="86" width="168" height="48" rx="5"/><path class="l2" d="M64 88v44M88 88v44M112 88v44M136 88v44M160 88v44M184 88v44"/>
<path class="f2" d="M57 86h13v28H57zM81 86h13v28H81zM129 86h13v28h-13zM153 86h13v28h-13zM177 86h13v28h-13z"/>
<circle class="f1" cx="252" cy="106" r="28"/><circle class="f2" cx="252" cy="106" r="9"/><circle class="f1" cx="252" cy="70" r="20"/><path class="l3" d="M252 18v92"/><path class="l1" d="M244 18h16M244 26h16"/></svg>''',
    "esportes": _A + '''
<path class="l1" d="M70 8h60M100 8v14M100 22l-16 16M100 22l16 16"/><rect class="f1" x="76" y="38" width="48" height="94" rx="14"/><path class="l2" d="M76 60h48M76 110h48"/>
<path class="l1" d="M142 70l12-6M144 86h14M142 102l12 6"/>
<path class="l3" d="M200 100h72"/><rect class="f2" x="186" y="74" width="14" height="52" rx="4"/><rect class="f3" x="174" y="84" width="11" height="32" rx="4"/><rect class="f2" x="272" y="74" width="14" height="52" rx="4"/><rect class="f3" x="287" y="84" width="11" height="32" rx="4"/>
<path class="l3" d="M174 134h126"/></svg>''',
    "idiomas": _A + '''
<circle class="l1" cx="160" cy="80" r="50"/><ellipse class="l3" cx="160" cy="80" rx="21" ry="50"/><path class="l3" d="M110 80h100M118 55h84M118 105h84"/>
<g><path class="f1" d="M34 24h84a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H66l-12 12V62H34a8 8 0 0 1-8-8V32a8 8 0 0 1 8-8z"/><text x="76" y="49">Hello</text></g>
<g><path class="f2" d="M206 14h84a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8h-20v12l-12-12h-52a8 8 0 0 1-8-8V22a8 8 0 0 1 8-8z"/><text x="248" y="39">Bonjour</text></g>
<g><path class="f2" d="M196 96h72a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8h-72a8 8 0 0 1-8-8v-22a8 8 0 0 1 8-8z"/><text x="232" y="121">Ciao</text></g></svg>''',
    "tecnologia": _A + '''
<rect class="f2" x="36" y="22" width="150" height="94" rx="8"/><path class="l3" d="M88 134h46M111 116v18"/><path class="l1" d="M74 54L58 69l16 15M148 54l16 15-16 15M120 46l-18 46"/>
<rect class="f3" x="214" y="40" width="56" height="94" rx="9"/><rect class="f1" x="222" y="54" width="40" height="22" rx="4"/><path class="l2" d="M224 88h36M224 98h36M224 108h22"/>
<path class="l1" d="M186 60h12M198 60v-34h44v14"/><circle class="f1" cx="198" cy="60" r="4"/><circle class="f1" cx="242" cy="26" r="4"/></svg>''',
    "jogos": _A + '''
<path class="l3" stroke-dasharray="5 6" d="M34 34h54v34h52V30h60v44h70"/><circle class="f1" cx="34" cy="34" r="7"/><circle class="f3" cx="88" cy="68" r="6"/><circle class="f3" cx="140" cy="30" r="6"/><circle class="f3" cx="200" cy="74" r="6"/>
<circle class="l1" cx="270" cy="66" r="19"/><path class="l1" d="M284 80l16 17"/><path class="l1" d="M264 61a6 6 0 1 1 8 6c-2 1-2 2-2 4M270 76v.5"/>
<path class="f2" d="M112 92h76c22 0 30 18 30 34 0 13-14 14-22 5l-10-11h-72l-10 11c-8 9-22 8-22-5 0-16 8-34 30-34z"/><path class="l1" d="M122 100v16M114 108h16"/><circle class="f1" cx="176" cy="102" r="4"/><circle class="f1" cx="186" cy="111" r="4"/></svg>''',
}
