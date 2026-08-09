// 注入设计图原始图标精灵（团团角色 + 全部图标），保证像素级还原。
// 来源：assets/_sprite.txt（与 static 原型一致）
const SPRITE = `<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<defs>
  <g id="ttHead">
    <ellipse cx="30" cy="37" rx="14.5" ry="15.5" fill="#CE8560" stroke="#96634A" stroke-width="2.4"/>
    <ellipse cx="30" cy="38" rx="7" ry="8" fill="#F6DCCB"/>
    <ellipse cx="90" cy="37" rx="14.5" ry="15.5" fill="#CE8560" stroke="#96634A" stroke-width="2.4"/>
    <ellipse cx="90" cy="38" rx="7" ry="8" fill="#F6DCCB"/>
    <path d="M60 22c22.5 0 34.5 15 34.5 34.5C94.5 77 79 91 60 91S25.5 77 25.5 56.5C25.5 37 37.5 22 60 22z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <ellipse cx="45" cy="46" rx="11" ry="7.5" fill="#FDF3EA"/>
    <ellipse cx="75" cy="46" rx="11" ry="7.5" fill="#FDF3EA"/>
    <path d="M60 55c11.5 0 18.5 6.5 18.5 14.5S70 83 60 83 41.5 78 41.5 69.5 48.5 55 60 55z" fill="#FDF3EA"/>
    <ellipse cx="38.5" cy="65" rx="6.2" ry="3.8" fill="#EEB2A2" opacity=".6"/>
    <ellipse cx="81.5" cy="65" rx="6.2" ry="3.8" fill="#EEB2A2" opacity=".6"/>
    <circle cx="47" cy="55" r="4.6" fill="#4A3B32"/><circle cx="48.6" cy="53.3" r="1.5" fill="#fff"/>
    <circle cx="73" cy="55" r="4.6" fill="#4A3B32"/><circle cx="74.6" cy="53.3" r="1.5" fill="#fff"/>
    <path d="M56.4 64.5q3.6-1.3 7.2 0-1.6 4.6-3.6 4.6t-3.6-4.6z" fill="#4A3B32"/>
    <path d="M60 69.2v2.6M60 71.8c-1.7 2.6-5 2.6-6.2.2M60 71.8c1.7 2.6 5 2.6 6.2.2" stroke="#96634A" stroke-width="1.7" fill="none" stroke-linecap="round"/>
  </g>
  <g id="ttGlasses">
    <circle cx="47" cy="55" r="10.5" fill="none" stroke="#8B6A50" stroke-width="2.1"/>
    <circle cx="73" cy="55" r="10.5" fill="none" stroke="#8B6A50" stroke-width="2.1"/>
    <path d="M57.5 55h5" stroke="#8B6A50" stroke-width="2.1" stroke-linecap="round"/>
  </g>
  <g id="ttBeret">
    <path d="M32 31c1.5-11.5 12-18 28-18s26.5 7 27 18c-8.5 5.5-17.5 7.5-27.5 7.5S40.5 36.5 32 31z" fill="#93AE9B" stroke="#6E8B77" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M36 27c6 3.5 14 5 24 5s18-1.5 24-4.5" stroke="#6E8B77" stroke-width="1.5" fill="none" opacity=".55"/>
    <circle cx="60" cy="10.5" r="3.8" fill="#93AE9B" stroke="#6E8B77" stroke-width="2"/>
  </g>
  <g id="ttTail">
    <path d="M0 0C-26 0-42-16-40-38" fill="none" stroke="#96634A" stroke-width="20" stroke-linecap="round"/>
    <path d="M0 0C-26 0-42-16-40-38" fill="none" stroke="#CE8560" stroke-width="16.4" stroke-linecap="round"/>
    <path d="M0 0C-26 0-42-16-40-38" fill="none" stroke="#F2DAC6" stroke-width="16.4" stroke-dasharray="8 14" stroke-dashoffset="6"/>
  </g>
  <symbol id="tt-hello" viewBox="0 0 200 214">
    <g transform="translate(88,168)"><use href="#ttTail"/></g>
    <path d="M100 100c25 0 39 20 41 44 2 22-14 36-41 36s-43-14-41-36c2-24 16-44 41-44z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <path d="M100 152c14 0 24 4 28 8-4 12-14 20-28 20s-24-8-28-20c4-4 14-8 28-8z" fill="#F2DAC6" opacity=".55"/>
    <ellipse cx="141" cy="118" rx="9.5" ry="11.5" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(26 141 118)"/>
    <rect x="74" y="134" width="49" height="36" rx="6" fill="#FDF3EA" stroke="#96634A" stroke-width="2.2"/>
    <path d="M74 143h49" stroke="#DCC7B4" stroke-width="1.7"/><path d="M88 134v36" stroke="#DCC7B4" stroke-width="1.7"/>
    <path d="M95 152h20M95 159h14" stroke="#C9B29E" stroke-width="1.7" stroke-linecap="round"/>
    <rect x="105" y="128" width="16" height="9" rx="2.5" fill="#E4885F" opacity=".85" transform="rotate(-8 113 132)"/>
    <ellipse cx="66" cy="152" rx="9.5" ry="11.5" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(-14 66 152)"/>
    <g transform="translate(100,64) scale(.95) translate(-60,-60)"><use href="#ttHead"/><use href="#ttGlasses"/><use href="#ttBeret"/></g>
  </symbol>
  <symbol id="tt-write" viewBox="0 0 200 214">
    <g transform="translate(86,170)"><use href="#ttTail"/></g>
    <path d="M100 104c25 0 39 19 41 42 2 22-14 36-41 36s-43-14-41-36c2-23 16-42 41-42z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <rect x="58" y="150" width="88" height="34" rx="6" fill="#FDF3EA" stroke="#96634A" stroke-width="2.2"/>
    <path d="M70 160h44M70 168h30M70 176h38" stroke="#D3BCA8" stroke-width="1.8" stroke-linecap="round"/>
    <rect x="126" y="154" width="14" height="9" rx="2" fill="#DFB65E" opacity=".8"/>
    <ellipse cx="70" cy="146" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(18 70 146)"/>
    <ellipse cx="132" cy="140" rx="9" ry="10.5" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(-30 132 140)"/>
    <path d="M136 138l16-24" stroke="#E4885F" stroke-width="6.5" stroke-linecap="round"/>
    <path d="M151 116l4-6 2 7z" fill="#F2DAC6" stroke="#96634A" stroke-width="1.6" stroke-linejoin="round"/>
    <g transform="translate(100,68) scale(.95) translate(-60,-60)"><use href="#ttHead"/><use href="#ttGlasses"/><use href="#ttBeret"/></g>
  </symbol>
  <symbol id="tt-lens" viewBox="0 0 200 214">
    <g transform="translate(86,170)"><use href="#ttTail"/></g>
    <path d="M100 104c25 0 39 19 41 42 2 22-14 36-41 36s-43-14-41-36c2-23 16-42 41-42z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <path d="M100 154c13 0 22 4 26 7-4 12-13 19-26 19s-22-7-26-19c4-3 13-7 26-7z" fill="#F2DAC6" opacity=".5"/>
    <ellipse cx="66" cy="150" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(-12 66 150)"/>
    <ellipse cx="138" cy="132" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(28 138 132)"/>
    <circle cx="150" cy="104" r="19" fill="#EAF1F6" fill-opacity=".8" stroke="#8B6A50" stroke-width="2.6"/>
    <path d="M141 118l-6 10" stroke="#8B6A50" stroke-width="5" stroke-linecap="round"/>
    <path d="M143 108l5-6 5 4 5-9" stroke="#87A991" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <g transform="translate(100,68) scale(.95) translate(-60,-60)"><use href="#ttHead"/><use href="#ttGlasses"/><use href="#ttBeret"/></g>
  </symbol>
  <symbol id="tt-study" viewBox="0 0 200 214">
    <g transform="translate(86,170)"><use href="#ttTail"/></g>
    <path d="M100 104c25 0 39 19 41 42 2 22-14 36-41 36s-43-14-41-36c2-23 16-42 41-42z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <path d="M60 152h80l-8 30H68z" fill="#FDF3EA" stroke="#96634A" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M100 152v30" stroke="#DCC7B4" stroke-width="1.8"/>
    <path d="M76 162h16M76 170h12M110 162h16M110 170h12" stroke="#CDB6A2" stroke-width="1.7" stroke-linecap="round"/>
    <ellipse cx="62" cy="148" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(-18 62 148)"/>
    <ellipse cx="140" cy="148" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(18 140 148)"/>
    <g transform="translate(100,68) scale(.95) translate(-60,-60)">
      <use href="#ttHead"/><use href="#ttGlasses"/>
      <path d="M24 56c0-22 16-34 36-34s36 12 36 34" fill="none" stroke="#9E8FC9" stroke-width="4.6" stroke-linecap="round"/>
      <rect x="15" y="50" width="15" height="22" rx="7" fill="#9E8FC9" stroke="#7E6DAF" stroke-width="2"/>
      <rect x="90" y="50" width="15" height="22" rx="7" fill="#9E8FC9" stroke="#7E6DAF" stroke-width="2"/>
      <use href="#ttBeret"/>
    </g>
  </symbol>
  <symbol id="tt-cozy" viewBox="0 0 200 214">
    <g transform="translate(86,170)"><use href="#ttTail"/></g>
    <path d="M100 104c25 0 39 19 41 42 2 22-14 36-41 36s-43-14-41-36c2-23 16-42 41-42z" fill="#D68E67" stroke="#96634A" stroke-width="2.4"/>
    <path d="M74 128h52c4 0 6 3 5 7l-6 26H75l-6-26c-1-4 1-7 5-7z" fill="#EBD9C6" opacity=".55"/>
    <rect x="82" y="140" width="36" height="30" rx="7" fill="#FDF3EA" stroke="#96634A" stroke-width="2.2"/>
    <path d="M118 148h8a7 7 0 010 14h-8" fill="none" stroke="#96634A" stroke-width="2.2"/>
    <path d="M92 134c0-4 4-4 4-8M104 134c0-4 4-4 4-8" stroke="#C9B29E" stroke-width="2" stroke-linecap="round" fill="none"/>
    <ellipse cx="74" cy="150" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(-14 74 150)"/>
    <ellipse cx="126" cy="150" rx="9.5" ry="11" fill="#CE8560" stroke="#96634A" stroke-width="2.3" transform="rotate(14 126 150)"/>
    <g transform="translate(100,68) scale(.95) translate(-60,-60)"><use href="#ttHead"/><use href="#ttGlasses"/><use href="#ttBeret"/></g>
  </symbol>
  <symbol id="tt-bust" viewBox="0 0 120 108">
    <g transform="translate(0,4)"><use href="#ttHead"/><use href="#ttGlasses"/><use href="#ttBeret"/></g>
  </symbol>
  <symbol id="logo-mark" viewBox="0 0 64 64">
    <rect x="2" y="2" width="60" height="60" rx="20" fill="#FCEFE6" stroke="#E9C8B1" stroke-width="2"/>
    <path d="M32 12a20 20 0 110 40 20 20 0 010-40z" fill="#fff" stroke="#E4885F" stroke-width="2" stroke-dasharray="2.4 5.2"/>
    <ellipse cx="20" cy="22" rx="7" ry="7.5" fill="#CE8560" stroke="#96634A" stroke-width="1.8"/>
    <ellipse cx="44" cy="22" rx="7" ry="7.5" fill="#CE8560" stroke="#96634A" stroke-width="1.8"/>
    <path d="M32 18c11 0 17 8 17 17S43 50 32 50 15 43 15 35s6-17 17-17z" fill="#D68E67" stroke="#96634A" stroke-width="1.9"/>
    <ellipse cx="25" cy="31" rx="5.5" ry="4" fill="#FDF3EA"/><ellipse cx="39" cy="31" rx="5.5" ry="4" fill="#FDF3EA"/>
    <path d="M32 35c6 0 9.5 3.5 9.5 7.5S37 49 32 49s-9.5-2.5-9.5-6.5S26 35 32 35z" fill="#FDF3EA"/>
    <circle cx="26" cy="35.5" r="2.3" fill="#4A3B32"/><circle cx="38" cy="35.5" r="2.3" fill="#4A3B32"/>
    <path d="M30 40.5q2-.8 4 0-1 2.6-2 2.6t-2-2.6z" fill="#4A3B32"/>
    <path d="M18 20c-1-7 8-11 14-11s15 4 14 11c-4.5 3-9 4-14 4s-9.5-1-14-4z" fill="#93AE9B" stroke="#6E8B77" stroke-width="1.8" stroke-linejoin="round"/>
  </symbol>
  <symbol id="ic-home" viewBox="0 0 24 24"><path d="M4 10.5L12 4l8 6.5V19a1.5 1.5 0 01-1.5 1.5h-13A1.5 1.5 0 014 19z"/><path d="M9.5 20.5v-6h5v6"/></symbol>
  <symbol id="ic-board" viewBox="0 0 24 24"><rect x="3.5" y="4" width="7" height="9" rx="2"/><rect x="13.5" y="4" width="7" height="5" rx="2"/><rect x="3.5" y="16" width="7" height="4" rx="1.6"/><rect x="13.5" y="12" width="7" height="8" rx="2"/></symbol>
  <symbol id="ic-chart" viewBox="0 0 24 24"><path d="M4 19h16"/><path d="M4.5 14.5l4.5-5 3.5 3 6-7.5"/><circle cx="9" cy="9.5" r="1.4"/><circle cx="12.5" cy="12.5" r="1.4"/></symbol>
  <symbol id="ic-me" viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></symbol>
  <symbol id="ic-plus" viewBox="0 0 24 24"><path d="M12 5.5v13M5.5 12h13"/></symbol>
  <symbol id="ic-back" viewBox="0 0 24 24"><path d="M14.5 5l-7 7 7 7"/></symbol>
  <symbol id="ic-right" viewBox="0 0 24 24"><path d="M9.5 5l7 7-7 7"/></symbol>
  <symbol id="ic-left" viewBox="0 0 24 24"><path d="M14.5 5l-7 7 7 7"/></symbol>
  <symbol id="ic-more" viewBox="0 0 24 24"><circle cx="5.5" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="18.5" cy="12" r="1.4" fill="currentColor" stroke="none"/></symbol>
  <symbol id="ic-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
  <symbol id="ic-book" viewBox="0 0 24 24"><path d="M4 5.5A1.5 1.5 0 015.5 4H10a2.5 2.5 0 012 2v12a2 2 0 00-2-1.5H5.5A1.5 1.5 0 014 15z"/><path d="M20 5.5A1.5 1.5 0 0018.5 4H14a2.5 2.5 0 00-2 2v12a2 2 0 012-1.5h4.5A1.5 1.5 0 0020 15z"/></symbol>
  <symbol id="ic-mic" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0013 0M12 18v3"/></symbol>
  <symbol id="ic-bell" viewBox="0 0 24 24"><path d="M6.5 9a5.5 5.5 0 0111 0c0 4 1.5 5.5 1.5 5.5h-14S6.5 13 6.5 9z"/><path d="M10 18a2 2 0 004 0"/></symbol>
  <symbol id="ic-check" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></symbol>
  <symbol id="ic-lock" viewBox="0 0 24 24"><rect x="4.5" y="10" width="15" height="10" rx="2.5"/><path d="M8 10V7.5a4 4 0 018 0V10"/></symbol>
  <symbol id="ic-drag" viewBox="0 0 24 24"><path d="M6 8.5h12M6 12h12M6 15.5h12"/></symbol>
  <symbol id="ic-pin" viewBox="0 0 24 24"><path d="M14 3l7 7-3 1-4.5 4.5L12 21l-1.5-5.5L6 14l4.5-4.5L13 6z"/></symbol>
  <symbol id="ic-edit" viewBox="0 0 24 24"><path d="M4 20l1-4.5L15.5 5A2.1 2.1 0 0119 8L8.5 19z"/><path d="M13.5 7l3.5 3.5"/></symbol>
  <symbol id="ic-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor" stroke="none"/></symbol>
  <symbol id="ic-flag" viewBox="0 0 24 24"><path d="M6 21V4"/><path d="M6 5h10l-2 3.5L16 12H6"/></symbol>
  <symbol id="ic-moon" viewBox="0 0 24 24"><path d="M19 14.5A8 8 0 019.5 5a8 8 0 109.5 9.5z"/></symbol>
  <symbol id="ic-heart" viewBox="0 0 24 24"><path d="M12 19.5S4.5 15 4.5 9.8A3.9 3.9 0 0112 7.5a3.9 3.9 0 017.5 2.3c0 5.2-7.5 9.7-7.5 9.7z"/></symbol>
  <symbol id="ic-run" viewBox="0 0 24 24"><circle cx="15" cy="5" r="2"/><path d="M8 21l3-5-3-3 1.5-5 4 2 2.5 2.5M6.5 11l2.5-3M14 16l3 5"/></symbol>
  <symbol id="ic-bulb" viewBox="0 0 24 24"><path d="M9 17a6 6 0 116 0v2H9z"/><path d="M10 21.5h4"/></symbol>
  <symbol id="ic-cal" viewBox="0 0 24 24"><rect x="4" y="5.5" width="16" height="14.5" rx="3"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/></symbol>
  <symbol id="ic-sparkle" viewBox="0 0 24 24"><path d="M12 4l1.9 4.6L18.5 10l-4.6 1.9L12 16.5l-1.9-4.6L5.5 10l4.6-1.4z"/><path d="M18.5 16.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/></symbol>
  <symbol id="ic-export" viewBox="0 0 24 24"><path d="M12 15.5V4.5M8 8l4-3.5L16 8"/><path d="M4.5 15v3.5A2 2 0 006.5 20.5h11a2 2 0 002-2V15"/></symbol>
  <symbol id="ic-shield" viewBox="0 0 24 24"><path d="M12 3.5l7 2.5v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/></symbol>
  <symbol id="ic-palette" viewBox="0 0 24 24"><path d="M12 3.5c4.7 0 8.5 3.5 8.5 7.8 0 2.6-2 3.7-3.7 3.7h-1.6c-1.2 0-2.1.9-2.1 2 0 .5.2.9.4 1.3.2.4.4.8.4 1.2 0 1.1-.9 1.9-2 1.9-4.7 0-8.4-3.9-8.4-8.9S7.3 3.5 12 3.5z"/><circle cx="8.5" cy="10" r="1.1" fill="currentColor" stroke="none"/><circle cx="12" cy="7.8" r="1.1" fill="currentColor" stroke="none"/><circle cx="15.6" cy="10" r="1.1" fill="currentColor" stroke="none"/></symbol>
  <symbol id="ic-set" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 14.5a1.6 1.6 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.6 1.6 0 00-2.7 1.1v.3a2 2 0 11-4 0v-.2a1.6 1.6 0 00-2.8-1.1l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.6 1.6 0 00-1.1-2.7H3.4a2 2 0 110-4h.2a1.6 1.6 0 001.1-2.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.6 1.6 0 002.7-1.1V3.4a2 2 0 114 0v.2a1.6 1.6 0 002.7 1.1l.1-.1a2 2 0 112.8 2.8l-.1.1a1.6 1.6 0 001.1 2.7h.3a2 2 0 110 4h-.2a1.6 1.6 0 00-1.5 1z"/></symbol>
  <symbol id="ic-wallet" viewBox="0 0 24 24"><rect x="3.5" y="6" width="17" height="13" rx="3"/><path d="M3.5 10h17M16 14.5h1.5"/></symbol>
  <symbol id="ic-refresh" viewBox="0 0 24 24"><path d="M20 11.5A8 8 0 006 6.2L4.5 7.8"/><path d="M4 12.5A8 8 0 0018 17.8l1.5-1.6"/><path d="M4.5 4v4h4M19.5 20v-4h-4"/></symbol>
  <symbol id="ic-eye-off" viewBox="0 0 24 24"><path d="M4 4l16 16"/><path d="M9.5 6.6A9 9 0 0112 6.5c5 0 8.5 5.5 8.5 5.5a15 15 0 01-3 3.6M6.4 8.4A15 15 0 003.5 12S7 17.5 12 17.5c1 0 2-.2 2.9-.6"/><path d="M10.4 10.5a2.2 2.2 0 003.1 3.1"/></symbol>
  <symbol id="ic-wave" viewBox="0 0 24 24"><path d="M3 12h2.5l2-6 3 12 3-9 2 5 2-3h4.5"/></symbol>
  <symbol id="ic-fire" viewBox="0 0 24 24"><path d="M12 3.5s5 4 5 8.5a5 5 0 01-10 0c0-1.5.6-2.7 1.3-3.6.4 1.2 1.2 2 2 2 0-3 1.7-5.4 1.7-6.9z"/></symbol>
  <symbol id="ic-leaf" viewBox="0 0 24 24"><path d="M5 19c-2-7 3-13 14-13.5.5 10-5 15-11 14"/><path d="M6.5 17.5c3-4 6.5-6 10-7.5"/></symbol>
  <symbol id="ic-tag" viewBox="0 0 24 24"><path d="M4 11V5.5A1.5 1.5 0 015.5 4H11l8.5 8.5a2 2 0 010 2.8l-4.2 4.2a2 2 0 01-2.8 0z"/><circle cx="8.2" cy="8.2" r="1.4"/></symbol>
  <symbol id="ic-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6"/></symbol>
  <symbol id="ic-play" viewBox="0 0 24 24"><path d="M8 5.5l11 6.5-11 6.5z"/></symbol>
  <symbol id="ic-trash" viewBox="0 0 24 24"><path d="M4.5 7h15M9.5 7V5a1 1 0 011-1h3a1 1 0 011 1v2"/><path d="M6.5 7l1 12a1.5 1.5 0 001.5 1.4h6a1.5 1.5 0 001.5-1.4l1-12"/></symbol>
  <symbol id="ic-cloud" viewBox="0 0 24 24"><path d="M7.5 18.5a4 4 0 01-.4-8A5.5 5.5 0 0118 11.6a3.5 3.5 0 01-.5 6.9z"/></symbol>
  <symbol id="ic-txt" viewBox="0 0 24 24"><path d="M5 6.5h14M5 12h14M5 17.5h8"/></symbol>
  <symbol id="ic-star" viewBox="0 0 24 24"><path d="M12 4l2.4 5 5.6.8-4 3.9 1 5.5-5-2.7-5 2.7 1-5.5-4-3.9 5.6-.8z"/></symbol>
  <symbol id="ic-wifi" viewBox="0 0 24 24"><path d="M4 9.5a12 12 0 0116 0M7 13a8 8 0 0110 0M10 16.4a3.5 3.5 0 014 0"/><circle cx="12" cy="19.5" r="1" fill="currentColor" stroke="none"/></symbol>
  <symbol id="ic-batt" viewBox="0 0 26 24"><rect x="2" y="8" width="18" height="9" rx="2.6"/><path d="M22.5 11.5v2.5"/><rect x="4" y="10" width="12" height="5" rx="1.4" fill="currentColor" stroke="none"/></symbol>
  <symbol id="ic-filter" viewBox="0 0 24 24"><path d="M4 5h16l-6.5 8v6l-3-1.5V13z"/></symbol>
  <symbol id="ic-chevron-up" viewBox="0 0 24 24"><path d="M6 14l6-6 6 6"/></symbol>
  <symbol id="ic-chevron-down" viewBox="0 0 24 24"><path d="M6 10l6 6 6-6"/></symbol>
  <symbol id="ic-close" viewBox="0 0 24 24"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/></symbol>
</defs>
</svg>`;

export default function Sprite() {
  return <div aria-hidden style={{ position: "absolute", width: 0, height: 0, overflow: "hidden" }} dangerouslySetInnerHTML={{ __html: SPRITE }} />;
}
