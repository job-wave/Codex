import {homeIcon,type HomeIcon} from '../home-icons';

export const playServices:{id:string;title:string;short:string;description:string;icon:HomeIcon;badge:string;art:string}[]=[
 {id:'profile',title:'AI 프로필 스튜디오',short:'프로필 사진',description:'규격과 스타일을 선택하고 사진을 단계별로 보정하세요.',icon:'checkFile',badge:'사진 편집 · 3~5분',art:'profile'},
 {id:'tarot',title:'AI 커리어 타로',short:'커리어 타로',description:'세 장의 카드로 현재와 도전, 다음 행동을 발견하세요.',icon:'compass',badge:'재미용 운세 · 3~5분',art:'tarot'},
 {id:'future',title:'AI 미래의 나',short:'미래의 나',description:'5년 후 커리어를 설계하고 비전 카드로 남겨보세요.',icon:'flag',badge:'비전 카드 · 5분',art:'future'},
 {id:'type',title:'AI 커리어 타입',short:'커리어 타입',description:'24가지 상황형 질문으로 8가지 업무 스타일을 탐색하세요.',icon:'layers',badge:'자기 탐색 · 5~8분',art:'type'},
 {id:'first-impression',title:'AI 면접 첫인상 코치',short:'첫인상 코치',description:'10가지 면접 질문에 답하고 나만의 개선 리포트를 만드세요.',icon:'mic',badge:'셀프 연습 · 5~10분',art:'coach'},
];
export function playRail(){
 return `<details class="jw-play-rail" id="jwPlayRail"><summary><span class="jw-play-rail-dot" aria-hidden="true">✦</span><span>AI PLAY</span></summary><div class="jw-play-rail-links">${playServices.map(s=>`<a href="/ai-play#${s.id}">${homeIcon(s.icon)}<span>${s.short}</span></a>`).join('')}</div></details>`;
}
