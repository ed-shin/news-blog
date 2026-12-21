import sharpService from 'astro/assets/services/sharp';

// 변경 금지 조건(공공누리 제3유형 등)의 사진은 파일 이름을 `이름.original.jpg`로 둔다.
// 크기도 형식도 바꾸지 않고 원본 파일을 그대로 내보낸다. 나머지 사진은 평소처럼 줄이고 webp로 바꾼다.
const isOriginal = (src) => String(typeof src === 'string' ? src : src?.src ?? '').includes('.original.');

export default {
  ...sharpService,
  validateOptions(options, config) {
    if (!isOriginal(options.src) || typeof options.src === 'string') return sharpService.validateOptions(options, config);
    const { width, height, format } = options.src;
    return { ...options, width, height, format, widths: undefined, densities: undefined, layout: undefined, fit: undefined, quality: undefined };
  },
  async transform(input, options, config) {
    if (isOriginal(options.src)) return { data: input, format: options.format };
    return sharpService.transform(input, options, config);
  },
};
