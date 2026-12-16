# AKASHA 제품 사이트 (akashalibrary.com)

룬 아뜰리에 회사 홈페이지(aira1346.github.io/runic-atelier)와 같은 정돈된 편집 디자인으로 다시 만든 AKASHA 소개 사이트입니다. 의존성 없는 정적 사이트이고 GitHub Pages로 배포합니다.

- 언어: 한국어 `/`, 영어 `/en/`, 일본어 `/ja/`
- 문구 원본: `build/content.py` (세 언어 한곳). 고친 뒤 `python3 build/build.py`로 페이지를 다시 만듭니다.
- 디자인: `assets/styles.css`, 메뉴 동작: `assets/script.js`
- 예전 ChatGPT Sites 주소의 `/gallery/` `/features/` `/updates/`는 같은 언어 첫 화면으로 넘어갑니다.
- 사용자 도메인: DNS를 GitHub Pages로 바꾼 **뒤에** `CNAME`(akashalibrary.com)을 추가하고 Pages 설정에서 HTTPS를 켭니다. 먼저 넣으면 github.io 주소가 아직 옛 사이트를 가리키는 akashalibrary.com으로 넘어가 새 화면을 확인할 수 없어요.

## 내용의 출처
- 첫 문장과 네 가지 이야기(여운·그때·열쇠·오래): 기존 akashalibrary.com(ChatGPT Sites 버전 31) 원문 그대로.
- 기능 설명·요구 사양·지원 언어: Steam 상점 공식 소개(2026-12-16 확인).
- 버전 1.10.0: 노션 AKASHA Project HQ 기준(Steam 1.10.0+28, Build 27354840, 2026-12-13 공개).
- 앱 화면: AKASHA 저장소의 Steam 상점용 캡처(`03_test/store-capture/final`, 2026-12-13), 로고: `assets/branding/akasha_mark.png`.

버전·숫자는 Steam·GitHub·노션의 실제 값만 씁니다. 새 버전이 공개되면 `build/content.py`의 `VERSION`을 고칩니다.
