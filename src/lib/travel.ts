import { getCollection, type CollectionEntry } from 'astro:content';

// 여행 코너(외국인용). 파일은 src/content/travel/<언어>/<묶음>/<글>.md, 묶음의 모음 글은 index.md.
// 주소는 /<언어>/korea/<묶음>/<글>/ 이다. 주소 규칙을 바꾸면 astro.config.mjs의 사이트맵 갱신일과
// scripts/indexnow.py도 함께 바꾼다.
export type Guide = CollectionEntry<'travel'>;
export const CORNER = 'Korea Notes';
export const CORNER_DEK = 'Short lists of places in Korea, checked against Korean sources and written for people who don’t read Korean.';

export async function getGuides() {
  // 초안은 src/content.config.ts가 배포 빌드에서 이미 뺐다
  const guides = await getCollection('travel');
  return guides.sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf() || a.id.localeCompare(b.id));
}

// 글 종류. 코너 첫 화면은 종류가 둘 이상일 때만 칸(label)을 나누고, 하나뿐이면 그 종류의 제목(title)을 쓴다
export const TOPICS = {
  eat: { label: 'Eat', title: 'Places to eat in Korea' },
  see: { label: 'See', title: 'Places to see in Korea' },
  around: { label: 'Getting around', title: 'Getting around Korea' },
} as const;
export type Topic = keyof typeof TOPICS;
export const ALL_TITLE = 'Eating, seeing and getting around Korea';

// id는 "en/culinary-class-wars" 또는 "en/culinary-class-wars/okdongsik"
const parts = (guide: Guide) => { const [lang, series, slug] = guide.id.split('/'); return { lang, series, slug }; };
export const langOf = (guide: Guide) => parts(guide).lang;
export const isRoundup = (guide: Guide) => !parts(guide).slug;
export const cornerUrl = (lang: string) => `/${lang}/korea/`;
export const guideUrl = (guide: Guide) => { const { lang, series, slug } = parts(guide); return `/${lang}/korea/${series}/${slug ? `${slug}/` : ''}`; };
export const roundupOf = (guide: Guide, all: Guide[]) => all.find((g) => g.id === `${parts(guide).lang}/${parts(guide).series}`);
export const placesIn = (roundup: Guide, all: Guide[]) => all.filter((g) => g.id.startsWith(`${roundup.id}/`));

// "Okdongsik: Ok Dong-sik's pork soup restaurant in Seoul" → 이름과 설명
export const splitTitle = (title: string) => { const i = title.indexOf(': '); return i > 0 ? { head: title.slice(0, i), tail: title.slice(i + 2) } : { head: title, tail: '' }; };
// 날짜만 적은 frontmatter는 UTC 자정이라 UTC로 읽는다
export const fmtDate = (date: Date) => date.toLocaleDateString('en-US', { timeZone: 'UTC', year: 'numeric', month: 'long', day: 'numeric' });
