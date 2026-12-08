# 온라인 입소상담 신청서. 칸의 name 은 접수 프로그램(앱스 스크립트)의 항목 이름과 똑같아야 합니다.
APPLY_URL = 'https://script.google.com/macros/s/AKfycbzpOxnqhFatza-tM_yqhHJ_00eBmhyRveslu0Iy-Mxr0Qfa9KGbEzzmobMInVdV7MmN/exec'
# 새 접수 알림 메일(폼스프리 「세종빌 입주상담 알림」 양식). 접수번호만 보냅니다.
NOTIFY_URL = 'https://formspree.io/f/xvkrgbyk'


def _lab(t, r):
    return f'<span class="ap-lab">{t} ' + ('<b class="req" aria-hidden="true">*</b>' if r else '<small>(선택)</small>') + '</span>'


def _req(r):
    return ' required' if r else ''


def text(name, r, label=None, attr='maxlength="100"'):
    return f'<label class="ap-f">{_lab(label or name, r)}<input type="text" name="{name}" {attr}{_req(r)}></label>'


def sel(name, r, opts, label=None):
    o = '' if len(opts) == 1 else '<option value="">선택해 주세요</option>'
    o += ''.join(f'<option>{x}</option>' for x in opts)
    return f'<label class="ap-f">{_lab(label or name, r)}<select name="{name}"{_req(r)}>{o}</select></label>'


def area(name, r, label=None, ph=''):
    return f'<label class="ap-f full">{_lab(label or name, r)}<textarea name="{name}" rows="3" maxlength="1000" placeholder="{ph}"{_req(r)}></textarea></label>'


def chips(name, r, opts, label=None, multi=False, none=None):
    kind = 'checkbox' if multi else 'radio'
    items = ''.join(
        f'<label class="ap-chip"><input type="{kind}" name="{name}" value="{x}"'
        f'{_req(r and not multi)}{" data-none" if x == none else ""}><span>{x}</span></label>' for x in opts)
    group = f' data-group="{name}"' if multi and r else ''
    return f'<fieldset class="full"{group}><legend>{_lab(label or name, r)}</legend><div class="ap-chips">{items}</div></fieldset>'


def sec(n, title, desc, body):
    d = f'<p class="ap-desc">{desc}</p>' if desc else ''
    return f'<section class="ap-sec"><h2><span class="ap-n">{n}</span>{title}</h2>{d}<div class="ap-grid">{body}</div></section>'


_KEEP = '보유 기간: 접수일로부터 1년, 기간이 지나거나 삭제를 요청하면 파기<br>동의를 거부할 수 있으며, 거부하면 온라인 신청은 어렵고 전화 상담은 가능합니다.'


def _agree(name, title, desc):
    return (f'<div class="ap-agree full"><strong>{title}</strong><p>{desc}<br>{_KEEP}</p>'
            f'<label class="ap-ck"><input type="checkbox" name="{name}" required> 동의합니다</label></div>')


def build(tel):
    s1 = sec(1, '보호자 정보', '상담 전화를 드릴 분을 적어 주세요.',
             text('보호자 성명', 1, attr='maxlength="30" autocomplete="name"')
             + sel('관계', 1, ['부', '모', '형제·자매', '친척', '후견인', '기관 담당자', '본인', '기타'], '이용 희망자와의 관계')
             + text('휴대전화', 1, attr='inputmode="tel" maxlength="13" autocomplete="tel" placeholder="010-0000-0000" pattern="0[0-9]{1,2}-?[0-9]{3,4}-?[0-9]{4}"')
             + sel('통화 편한 시간', 0, ['오전', '점심시간', '오후', '언제든지'], '통화하기 편한 시간')
             + text('거주 지역', 1, attr='maxlength="60" placeholder="예: 세종시 한솔동"'))
    info = ('<div class="ap-info full"><strong>서비스 지원 종합조사 점수란?</strong><br>'
            '국민연금공단이 일상생활에 도움이 얼마나 필요한지 조사해 매기는 점수입니다. 거주시설은 이 중 <b>기능제한(X1) 점수</b>를 봅니다.<br>'
            '세종빌과 같은 장애유형별 거주시설의 기준은 <b>성인 120점 이상, 아동 110점 이상</b>입니다.<br>'
            '<b class="ap-em">점수를 몰라도, 조사를 받은 적이 없어도 상담 신청은 할 수 있습니다.</b><br>'
            '확인 방법: 조사 결과 통지서를 보시거나, 주소지 읍·면·동 행정복지센터에 문의해 주세요.</div>')
    s2 = sec(2, '이용 희망자 정보', '주민등록번호는 받지 않습니다.',
             text('이용 희망자 성명', 1, '성명', 'maxlength="30"')
             + text('출생연도', 1, attr='inputmode="numeric" maxlength="4" pattern="(19|20)[0-9]{2}" placeholder="예: 2000"')
             + sel('성별', 1, ['남'])
             + sel('장애유형', 1, ['지적장애', '자폐성장애', '지체장애', '뇌병변장애', '시각장애', '청각장애', '언어장애', '정신장애', '기타'], '주 장애유형')
             + sel('장애 정도', 1, ['심한 장애', '심하지 않은 장애', '잘 모름'])
             + text('중복 장애', 0)
             + sel('현재 생활하는 곳', 1, ['가정', '다른 거주시설', '병원', '기타'])
             + sel('수급 여부', 0, ['수급자', '비수급자', '잘 모름'])
             + info
             + chips('종합조사 이력', 1, ['받았고 점수를 알아요', '받았지만 점수를 몰라요', '받은 적 없어요', '잘 모르겠어요'], '서비스 지원 종합조사를 받은 적이 있나요?')
             + text('기능제한(X1) 점수', 0, attr='inputmode="numeric" maxlength="10" placeholder="아는 경우에만 숫자로"'))
    s3 = sec(3, '학교·시설 이용 경험', '해당하는 것을 골라 주세요.',
             chips('학교 경험', 1, ['특수학교', '일반학교 특수학급', '일반학교 일반학급', '다닌 적 없음'], '학교 경험 (여러 개 선택 가능)', True, '다닌 적 없음')
             + chips('최근 학교 상태', 0, ['재학 중', '졸업', '중간에 그만둠'], '가장 최근 학교의 상태')
             + chips('시설 이용 경험', 1, ['장애인 거주시설', '공동생활가정(그룹홈)', '주간보호시설', '보호작업장 등 직업재활시설', '장애인복지관', '기타', '없음'], '이용한 적 있는 사회복지시설·기관 (여러 개 선택 가능)', True, '없음')
             + area('시설 이름·기간', 0, '시설 이름과 이용 기간', '예: ○○주간보호센터, 2023년~2025년'))
    lv = ['혼자 가능', '약간의 도움', '전적인 지원']
    s4 = sec(4, '일상생활 정도', '평소 모습에 가까운 것을 골라 주세요.',
             chips('식사하기', 1, lv) + chips('대소변 처리', 1, lv, '대·소변 처리') + chips('씻기', 1, lv, '씻기(양치·세면·목욕)')
             + chips('옷 입고 벗기', 1, lv) + chips('걷기·이동', 1, lv)
             + chips('의사소통', 1, ['말로 표현 가능', '간단한 말·몸짓', '표현이 어려움']))
    s5 = sec(5, '건강과 생활 특성', '안전한 상담 준비를 위한 내용입니다. 자세한 사항은 만나서 여쭙겠습니다.',
             chips('복용 중인 약', 1, ['있음', '없음'])
             + area('질환·복용약·알레르기', 0, '주요 질환·복용약·알레르기', '예: 뇌전증 약 복용')
             + chips('지원이 필요한 행동', 1, ['다른 사람을 때리거나 밀치는 행동', '자신을 다치게 하는 행동', '성과 관련해 지도가 필요한 행동', '물건을 던지거나 부수는 행동', '기타', '없음'], '함께 생활할 때 특별한 지원이 필요한 행동 (여러 개 선택 가능)', True, '없음')
             + area('행동 상황·빈도', 0, '어떤 상황에서, 얼마나 자주 나타나나요?', '예: 낯선 환경에서 큰 소리를 냄')
             + '<p class="ap-info full">입소 여부는 이 답변만으로 정하지 않으며, 상담과 판정회의를 거쳐 함께 살아가는 분들의 안전과 필요한 지원을 살펴 결정합니다.</p>')
    s6 = sec(6, '상담 신청 내용', '',
             area('이용 이유', 1, '거주시설 이용을 원하는 이유', '예: 보호자 거주지와 가까운 곳에서 생활하기를 희망')
             + chips('당사자 의사', 1, ['희망함', '모호함', '원하지 않음', '확인이 어려움'], '이용 당사자의 의사')
             + sel('희망 시기', 1, ['가능한 빨리', '6개월 이내', '1년 이내', '미정'], '이용 희망 시기')
             + sel('알게 된 경로', 0, ['홈페이지·인터넷', '행정복지센터·시청', '복지기관', '지인 소개', '기타'], '세종빌을 알게 된 경로')
             + area('좋아하는 것·바라는 생활', 0, '이용 당사자가 좋아하는 것·바라는 생활', '예: 노래 부르기, 자전거 타기'))
    s7 = sec(7, '개인정보 동의', '두 동의는 법에 따라 따로 받습니다. 자세한 내용은 <a href="/privacy.html">개인정보처리방침</a>을 확인해 주세요.',
             _agree('개인정보 동의', '개인정보 수집·이용 동의 (필수)', '목적: 입소상담 연락, 대기자 관리<br>항목: 보호자 성명·관계·연락처·거주지역·통화 시간, 이용 희망자 성명·출생연도·성별·생활 장소·일상생활 정도, 학교·시설 이용 경험, 신청 내용')
             + _agree('민감정보 동의', '민감정보 수집·이용 동의 (필수)', '목적: 상담 준비와 지원 필요 정도 파악<br>항목: 장애유형·정도, 질환·복용약·알레르기, 행동 특성, 수급 여부, 서비스 지원 종합조사 이력·점수')
             + '<label class="ap-ck full"><input type="checkbox" name="당사자 동의 확인" required> 이용 당사자(또는 법정대리인)의 동의를 받아 작성합니다. (필수)</label>')
    return f'''<div class="ap">
<p class="ap-lead">남겨 주신 내용을 확인한 뒤 전화드리고 대면상담 일정을 잡습니다.<br>세종빌은 <b class="ap-em">남성 지적장애인</b> 거주시설입니다.</p>
<ol class="ap-flow" aria-label="상담 진행 순서"><li>1. 온라인 신청</li><li>2. 전화 연락</li><li>3. 대면상담</li></ol>
<div class="ap-warn"><strong>꼭 확인해 주세요</strong><br>이 신청은 <b>상담 접수</b>이며 입소 확정이 아닙니다. 거주시설 이용은 시·군·구청에 별도로 신청하고 적격성 심사를 거쳐 결정됩니다.</div>
<noscript><p class="ap-warn">이 화면에서 신청하려면 자바스크립트가 필요합니다. 전화({tel})로 상담해 주세요.</p></noscript>
<form id="applyform" method="post" data-url="{APPLY_URL}" data-notify="{NOTIFY_URL}">
{s1}{s2}{s3}{s4}{s5}{s6}{s7}
<div class="ap-hp" aria-hidden="true"><label>홈주소<input type="text" name="홈주소" tabindex="-1" autocomplete="off"></label></div>
<p id="applymsg" class="ap-msg" role="alert"></p>
<button class="btn red ap-send" type="submit" disabled>상담 신청하기</button>
</form>
<div id="applydone" class="ap-done" tabindex="-1" hidden><h2>상담 신청이 접수되었습니다</h2><p>접수번호 <b id="applyno"></b></p><p>확인한 뒤 전화드리겠습니다.</p><a class="btn red" href="/">처음으로</a></div>
<p class="ap-tel">전화 상담: <a href="tel:{tel}">{tel}</a></p>
</div>'''
