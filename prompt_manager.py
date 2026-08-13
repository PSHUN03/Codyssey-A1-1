"""나만의 프롬프트 관리 (My Prompt Manager)

이전 미션에서 만든 AI 프롬프트를 한곳에 모아 두고
추가 / 조회 / 검색 / 즐겨찾기 등으로 관리하는 콘솔 프로그램이다.

- Python 3.10 이상에서 동작한다.
- 외부 라이브러리 없이 표준 라이브러리(json, os, sys)만 사용한다.
"""

import json
import os
import sys

# 출력 인코딩을 UTF-8로 맞춰 한글과 이모지가 깨지지 않도록 한다.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, OSError):
    pass

# 미리 정의된 카테고리 목록
CATEGORIES = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화", "기타"]

DATA_FILE = "prompts.json"   # 보너스: 프롬프트를 저장할 JSON 파일
EXPORT_DIR = "exports"       # 보너스: Markdown 파일을 내보낼 폴더
LINE = "─" * 44              # 화면을 구분해 주는 가로선


def make_prompt(title, content, category, favorite=False):
    """프롬프트 한 개를 딕셔너리로 만들어 돌려준다."""
    return {
        "title": title,
        "content": content,
        "category": category,
        "favorite": favorite,
        "views": 0,
    }


def get_default_prompts():
    """이전 미션에서 작성한 프롬프트를 기본 데이터(리스트)로 돌려준다."""
    return [
        make_prompt(
            "블로그 글 작성 도우미",
            "당신은 10년 경력의 전문 블로거입니다.\n"
            "주어진 주제에 대해 SEO에 최적화된 블로그 글을 작성해 주세요.\n"
            "서론, 본론, 결론 구조를 갖추고 문단마다 소제목을 답니다.\n"
            "마지막에 독자의 관심을 끄는 제목 후보를 3개 제안해 주세요.\n"
            "주제: {주제}",
            "텍스트 생성",
            favorite=True,
        ),
        make_prompt(
            "제품 썸네일 이미지 생성",
            "다음 제품의 매력적인 썸네일 이미지를 생성해 주세요.\n"
            "제품: {제품명}\n"
            "스타일: 미니멀한 스튜디오 조명, 파스텔 배경, 부드러운 그림자\n"
            "구도: 정면 45도, 제품이 화면의 60%를 차지하도록\n"
            "비율: 1:1 / 고해상도 / 텍스트 없음",
            "이미지 생성",
        ),
        make_prompt(
            "숏폼 광고 스크립트 작성",
            "15초짜리 숏폼 광고 영상의 스크립트를 작성해 주세요.\n"
            "제품: {제품명}, 타깃: {타깃 고객}\n"
            "구성: 0~3초 후킹 문장, 3~10초 핵심 장점 2가지, 10~15초 행동 유도\n"
            "장면마다 화면 설명과 나레이션을 나누어 표로 정리해 주세요.",
            "영상 생성",
        ),
        make_prompt(
            "IT 컨설턴트 페르소나",
            "당신은 15년 경력의 IT 컨설턴트입니다.\n"
            "전문 용어는 반드시 쉬운 비유로 한 번 더 풀어서 설명합니다.\n"
            "답변은 (1) 현재 상황 요약 (2) 선택지 비교 (3) 추천안과 근거\n"
            "순서로 구성하고, 마지막에 다음 행동 3가지를 제안합니다.",
            "페르소나",
            favorite=True,
        ),
        make_prompt(
            "뉴스레터 요약 자동화",
            "아래 뉴스 기사 목록을 사내 뉴스레터용으로 정리해 주세요.\n"
            "각 기사마다 한 줄 제목과 2문장 요약을 만들고,\n"
            "마지막에 '오늘의 인사이트'를 3줄로 정리합니다.\n"
            "말투는 정중하지만 간결한 존댓말로 통일해 주세요.\n"
            "기사 목록: {기사}",
            "자동화",
        ),
    ]


def print_title(text):
    """기능 제목을 화면 위쪽에 출력한다."""
    print(f"\n=== {text} ===")


def input_required(label):
    """빈 값이 들어오면 다시 물어보는 입력 함수."""
    while True:
        value = input(label).strip()
        if value:
            return value
        print("[안내] 값이 비어 있습니다. 다시 입력해 주세요.")


def format_prompt(number, prompt):
    """목록에 출력할 한 줄 문자열을 만든다."""
    star = " ⭐" if prompt["favorite"] else ""
    return f"{number}. [{prompt['category']}] {prompt['title']}{star}"


def print_prompts(items):
    """(번호, 프롬프트) 쌍의 목록을 화면에 출력한다."""
    for number, prompt in items:
        print(format_prompt(number, prompt))


def ask_index(prompts, label):
    """프롬프트 번호를 입력받아 리스트 인덱스로 바꿔 준다. 잘못되면 None."""
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return None

    answer = input(label).strip()
    if not answer.isdigit():
        print("\n[안내] 숫자로 된 번호를 입력해 주세요.")
        return None

    index = int(answer) - 1
    if index < 0 or index >= len(prompts):
        print(f"\n[안내] 1 ~ {len(prompts)}번 사이의 번호만 입력할 수 있습니다.")
        return None
    return index


def choose_category():
    """미리 정의된 카테고리를 고르거나 직접 입력하게 한다."""
    print("\n카테고리 선택:")
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"{number}) {name}")
    print(f"{len(CATEGORIES) + 1}) 직접 입력")

    while True:
        answer = input("선택: ").strip()
        if answer.isdigit():
            choice = int(answer)
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
            if choice == len(CATEGORIES) + 1:
                return input_required("카테고리 이름: ")
        print("[안내] 목록에 있는 번호를 입력해 주세요.")


def add_prompt(prompts):
    """새 프롬프트를 입력받아 리스트에 추가한다."""
    print_title("프롬프트 추가")

    title = input_required("제목: ")
    content = input_required("내용: ")
    category = choose_category()

    prompts.append(make_prompt(title, content, category))
    print(f"\n'{title}' 프롬프트가 추가되었습니다!")


def show_list(prompts):
    """저장된 모든 프롬프트를 번호와 함께 출력한다."""
    print_title("프롬프트 목록")

    if not prompts:
        print("등록된 프롬프트가 없습니다. 1번 메뉴로 먼저 추가해 주세요.")
        return

    print_prompts(list(enumerate(prompts, start=1)))
    print(f"\n총 {len(prompts)}개의 프롬프트")


def show_by_category(prompts):
    """카테고리를 고르면 그 카테고리의 프롬프트만 출력한다."""
    print_title("카테고리별 조회")

    # 기본 카테고리 + 사용자가 직접 입력한 카테고리를 함께 보여 준다.
    names = list(CATEGORIES)
    for prompt in prompts:
        if prompt["category"] not in names:
            names.append(prompt["category"])

    for number, name in enumerate(names, start=1):
        print(f"{number}) {name}")

    answer = input("선택: ").strip()
    if not answer.isdigit() or not 1 <= int(answer) <= len(names):
        print("\n[안내] 목록에 있는 번호를 입력해 주세요.")
        return

    selected = names[int(answer) - 1]
    found = [(i, p) for i, p in enumerate(prompts, start=1) if p["category"] == selected]

    if not found:
        print(f"\n[{selected}] 카테고리에는 등록된 프롬프트가 없습니다.")
        return

    print(f"\n[{selected}] 카테고리 프롬프트:")
    print_prompts(found)
    print(f"\n총 {len(found)}개의 프롬프트")


def search_prompt(prompts):
    """키워드가 제목 또는 내용에 들어 있는 프롬프트를 찾는다."""
    print_title("프롬프트 검색")

    keyword = input_required("검색어: ").lower()
    found = [
        (i, p)
        for i, p in enumerate(prompts, start=1)
        if keyword in p["title"].lower() or keyword in p["content"].lower()
    ]

    if not found:
        print(f"\n'{keyword}' 에 대한 검색 결과가 없습니다.")
        return

    print("\n검색 결과:")
    print_prompts(found)
    print(f"\n{len(found)}개의 프롬프트를 찾았습니다.")


def show_detail(prompts):
    """번호를 입력받아 프롬프트 전체 내용을 보여 주고 조회수를 1 올린다."""
    print_title("프롬프트 상세 보기")

    index = ask_index(prompts, "번호 입력: ")
    if index is None:
        return

    prompt = prompts[index]
    prompt["views"] += 1          # 보너스: 사용 횟수(조회수) 기록

    print()
    print(LINE)
    print(f"제목: {prompt['title']}")
    print(f"카테고리: {prompt['category']}")
    print(f"즐겨찾기: {'⭐' if prompt['favorite'] else '없음'}")
    print(f"조회수: {prompt['views']}회")
    print(LINE)
    print("내용:")
    print(prompt["content"])
    print(LINE)


def toggle_favorite(prompts):
    """번호를 입력받아 즐겨찾기를 추가하거나 해제한다."""
    print_title("즐겨찾기 관리")

    index = ask_index(prompts, "프롬프트 번호 입력: ")
    if index is None:
        return

    prompt = prompts[index]
    prompt["favorite"] = not prompt["favorite"]

    if prompt["favorite"]:
        print(f"\n'{prompt['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
    else:
        print(f"\n'{prompt['title']}' 프롬프트를 즐겨찾기에서 해제했습니다.")


def show_favorites(prompts):
    """즐겨찾기한 프롬프트만 모아서 출력한다."""
    print_title("즐겨찾기 목록")

    found = [(i, p) for i, p in enumerate(prompts, start=1) if p["favorite"]]
    if not found:
        print("즐겨찾기한 프롬프트가 없습니다. 6번 메뉴에서 추가할 수 있습니다.")
        return

    print_prompts(found)
    print(f"\n총 {len(found)}개의 즐겨찾기")


def edit_prompt(prompts):
    """기존 프롬프트의 제목, 내용, 카테고리를 수정한다."""
    print_title("프롬프트 수정")

    index = ask_index(prompts, "수정할 프롬프트 번호: ")
    if index is None:
        return

    prompt = prompts[index]
    print("\n(그냥 엔터를 누르면 기존 값을 그대로 둡니다.)")

    title = input(f"제목 [{prompt['title']}]: ").strip()
    if title:
        prompt["title"] = title

    content = input("내용 (새로 입력): ").strip()
    if content:
        prompt["content"] = content

    if input(f"카테고리를 [{prompt['category']}] 에서 변경할까요? (y/N): ").strip().lower() == "y":
        prompt["category"] = choose_category()

    print(f"\n'{prompt['title']}' 프롬프트를 수정했습니다.")


def delete_prompt(prompts):
    """번호를 입력받아 프롬프트를 삭제한다."""
    print_title("프롬프트 삭제")

    index = ask_index(prompts, "삭제할 프롬프트 번호: ")
    if index is None:
        return

    prompt = prompts[index]
    answer = input(f"'{prompt['title']}' 프롬프트를 정말 삭제할까요? (y/N): ").strip().lower()
    if answer != "y":
        print("삭제를 취소했습니다.")
        return

    prompts.pop(index)
    print(f"\n'{prompt['title']}' 프롬프트를 삭제했습니다.")


def show_top_viewed(prompts):
    """조회수가 높은 순서대로 프롬프트를 보여 준다."""
    print_title("조회수 Top 목록")

    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return

    ranked = sorted(enumerate(prompts, start=1), key=lambda pair: pair[1]["views"], reverse=True)

    for rank, (number, prompt) in enumerate(ranked[:5], start=1):
        star = " ⭐" if prompt["favorite"] else ""
        print(f"{rank}위 | 조회 {prompt['views']}회 | [{prompt['category']}] {prompt['title']}{star} (번호 {number})")

    print(f"\n상세 보기(5번)를 실행할 때마다 조회수가 올라갑니다.")


def save_to_json(prompts):
    """프롬프트 전체를 JSON 파일로 저장한다."""
    print_title("JSON 파일로 저장")

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(prompts, file, ensure_ascii=False, indent=2)
    except OSError:
        print("파일을 저장하지 못했습니다. 폴더 권한을 확인해 주세요.")
        return

    print(f"{len(prompts)}개의 프롬프트를 '{DATA_FILE}' 파일에 저장했습니다.")


def load_from_json(prompts):
    """JSON 파일에서 프롬프트를 읽어 현재 목록을 교체한다."""
    print_title("JSON 파일에서 불러오기")

    if not os.path.exists(DATA_FILE):
        print(f"'{DATA_FILE}' 파일이 없습니다. 11번 메뉴로 먼저 저장해 주세요.")
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded = json.load(file)
    except (OSError, json.JSONDecodeError):
        print("파일을 읽을 수 없습니다. 파일 내용을 확인해 주세요.")
        return

    prompts.clear()
    for item in loaded:
        prompt = make_prompt(
            item.get("title", "제목 없음"),
            item.get("content", ""),
            item.get("category", "기타"),
            item.get("favorite", False),
        )
        prompt["views"] = item.get("views", 0)
        prompts.append(prompt)

    print(f"{len(prompts)}개의 프롬프트를 불러왔습니다.")


def safe_filename(name):
    """파일 이름으로 쓸 수 없는 글자를 밑줄로 바꾼다."""
    result = ""
    for char in name:
        result += "_" if char in '\\/:*?"<>| ' else char
    return result + ".md"


def export_markdown(prompts):
    """전체 프롬프트를 카테고리별 Markdown 파일로 내보낸다."""
    print_title("카테고리별 Markdown 내보내기")

    if not prompts:
        print("내보낼 프롬프트가 없습니다.")
        return

    os.makedirs(EXPORT_DIR, exist_ok=True)

    grouped = {}
    for prompt in prompts:
        grouped.setdefault(prompt["category"], []).append(prompt)

    for category, items in grouped.items():
        path = os.path.join(EXPORT_DIR, safe_filename(category))
        with open(path, "w", encoding="utf-8") as file:
            file.write(f"# {category}\n\n")
            for prompt in items:
                star = " ⭐" if prompt["favorite"] else ""
                file.write(f"## {prompt['title']}{star}\n\n")
                file.write(f"- 카테고리: {category}\n")
                file.write(f"- 조회수: {prompt['views']}회\n\n")
                file.write("```\n" + prompt["content"] + "\n```\n\n")
        print(f"- {path} ({len(items)}개)")

    print(f"\n총 {len(grouped)}개의 카테고리 파일을 '{EXPORT_DIR}' 폴더에 만들었습니다.")


def show_menu():
    """메뉴를 화면에 출력한다."""
    print("\n=== 나만의 프롬프트 관리 ===")
    print(" 1. 프롬프트 추가")
    print(" 2. 프롬프트 목록")
    print(" 3. 카테고리별 조회")
    print(" 4. 프롬프트 검색")
    print(" 5. 프롬프트 상세 보기")
    print(" 6. 즐겨찾기 관리")
    print(" 7. 즐겨찾기 목록")
    print(" 8. 프롬프트 수정")
    print(" 9. 프롬프트 삭제")
    print("10. 조회수 Top 목록")
    print("11. JSON 파일로 저장")
    print("12. JSON 파일에서 불러오기")
    print("13. Markdown으로 내보내기")
    print(" 0. 종료")


def main():
    """프로그램 진입점. 메뉴를 반복해서 보여 주고 선택한 기능을 실행한다."""
    prompts = get_default_prompts()
    print(f"기본 프롬프트 {len(prompts)}개를 불러왔습니다.")

    while True:
        show_menu()

        try:
            choice = input("선택: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n프로그램을 종료합니다.")
            break

        if choice == "0":
            print("\n프로그램을 종료합니다. 안녕히 가세요!")
            break
        elif choice == "1":
            add_prompt(prompts)
        elif choice == "2":
            show_list(prompts)
        elif choice == "3":
            show_by_category(prompts)
        elif choice == "4":
            search_prompt(prompts)
        elif choice == "5":
            show_detail(prompts)
        elif choice == "6":
            toggle_favorite(prompts)
        elif choice == "7":
            show_favorites(prompts)
        elif choice == "8":
            edit_prompt(prompts)
        elif choice == "9":
            delete_prompt(prompts)
        elif choice == "10":
            show_top_viewed(prompts)
        elif choice == "11":
            save_to_json(prompts)
        elif choice == "12":
            load_from_json(prompts)
        elif choice == "13":
            export_markdown(prompts)
        else:
            print("\n[안내] 잘못된 번호입니다. 메뉴에서 다시 선택해 주세요.")


if __name__ == "__main__":
    main()
