// 修改每屏内容时，优先改这个数组。页面导航、卡片和复制按钮都会自动同步。
const screens = [
  {
    id: "screen-1",
    number: 1,
    name: "首屏主视觉",
    goal: "第一眼吸引点击，快速建立“高颜值 + 保温保冷 + 樱桃设计”的认知。",
    size: "淘宝长图：750px 宽，高度 900-1100px；Shopee / TikTok：1:1 或 4:5。",
    layout:
      "产品大图放右侧，完整展示；左侧放品牌、标题、保温保冷角标、2个核心功能标签；背景浅粉白渐变，少量樱桃元素点缀。",
    title: "Cherry Tumbler Cup",
    subtitle: "Cute Style for Hot & Cold Drinks",
    points: ["12H HOT", "24H COLD", "Foldable Straw Lid", "Easy Grip Handle"],
    reference: "正面整杯实拍、吸管打开实拍、手柄实拍。",
    prompt:
      "Create a premium e-commerce hero page for a pink cherry tumbler cup. Keep the tumbler exactly consistent with the real product: matte pastel pink body, upper body with dense red and light pink cherry print, silver stainless rim, pink lid, foldable pink straw in upright drinking position, large rectangular side handle with dark gray anti-slip grip insert, and H LiKE logo near the lower body. Use a clean pale pink and white gradient background with subtle cherry decorations. Place the product large on the right side. On the left side add the title “Cherry Tumbler Cup”, subtitle “Cute Style for Hot & Cold Drinks”, and feature tags: “12H HOT”, “24H COLD”, “Foldable Straw Lid”, and “Easy Grip Handle”. Clean, feminine, high-conversion Taobao / Shopee / TikTok style, mobile-friendly.",
    note:
      "产品一定要完整；吸管、手柄、logo 不能变形；不要把樱桃图案改掉；首屏文案不要太多。",
  },
  {
    id: "screen-2",
    number: 2,
    name: "颜值场景页",
    goal: "突出樱桃设计的高颜值，增强用户好感。",
    size: "750 × 1000 左右。",
    layout:
      "杯子放中间偏右；场景为柔和粉色桌面；道具可以包含樱桃、花朵、香薰、书本、布料；左侧或上方放标题和短文案。",
    title: "Cute Cherry Design",
    subtitle: "Brighten Your Everyday Drink",
    points: ["Sweet and lovely look", "Perfect for daily use", "Cute but practical"],
    reference: "正面整杯实拍，背面实拍辅助校正。",
    prompt:
      "Create a soft feminine lifestyle detail page for a pink cherry tumbler. Keep the tumbler exactly consistent with the real product. Place it in a premium pink tabletop scene with cherries, flowers, books, light fabric, and subtle decorative items. Show the tumbler clearly and fully, with a soft bright lighting style. Add the title “Cute Cherry Design”, subtitle “Brighten Your Everyday Drink”, and short lines: “Sweet and lovely look”, “Perfect for daily use”, and “Cute but practical”. Cute, clean, premium Taobao detail page style.",
    note: "氛围要高级，不要太杂；道具只是辅助，杯子始终是主角。",
  },
  {
    id: "screen-3",
    number: 3,
    name: "多场景使用页",
    goal: "让用户快速理解适用人群和适用场景。",
    size: "750 × 1000 左右。",
    layout:
      "3-4个小场景拼图，可组合办公桌、学习桌、通勤、居家；中间或一侧可放主产品大图。",
    title: "For Home, Office & Travel",
    subtitle: "One Cup for Your Daily Routine",
    points: ["Work", "Study", "Commute", "Leisure"],
    reference: "整杯实拍为主体参考。",
    prompt:
      "Create a multi-scene e-commerce detail page for a pink cherry tumbler. Keep the tumbler exactly consistent with the real product. Show the tumbler in multiple daily scenes such as home, office, study, and travel. Use a collage or modular layout with 3 to 4 small scenes and one main product image. Add the title “For Home, Office & Travel”, subtitle “One Cup for Your Daily Routine”, and small labels “Work”, “Study”, “Commute”, and “Leisure”. Clean and practical, premium mobile-friendly layout.",
    note: "不需要真人脸；不同场景里的杯子要统一。",
  },
  {
    id: "screen-4",
    number: 4,
    name: "304不锈钢内胆页",
    goal: "建立材质信任感。",
    size: "750 × 950 左右。",
    layout:
      "左边标题 + SUS304 金属徽章；右边放内胆俯视图和金属特写；附 3 个勾选卖点。",
    title: "304 Stainless Steel Inner Tank",
    subtitle: "Clean, Durable and Easy to Wash",
    points: ["Corrosion resistant", "Easy to clean", "Food-contact material"],
    reference: "杯口顶部实拍，内胆实拍如果后续补拍更好。",
    prompt:
      "Create a material-focused e-commerce detail page for a pink cherry tumbler. Emphasize the 304 stainless steel inner tank. Show a top-down inner tank view and a close-up of the stainless steel rim while preserving the real exterior cherry pattern and handle. Add a metallic shield icon labeled “SUS 304”. Add the title “304 Stainless Steel Inner Tank”, subtitle “Clean, Durable and Easy to Wash”, and three check-point benefits: “Corrosion resistant”, “Easy to clean”, and “Food-contact material”. Soft pink and silver premium layout.",
    note: "金属质感要高级、干净；不建议写“medical grade”。",
  },
  {
    id: "screen-5",
    number: 5,
    name: "保温保冷页",
    goal: "强化核心功能卖点。",
    size: "750 × 950 左右。",
    layout: "左暖右冷分屏；中间放产品；左侧热饮氛围，右侧冰饮氛围。",
    title: "Hot & Cold Insulated",
    subtitle: "Enjoy Your Drink at the Right Temperature",
    points: ["Keeps Warm", "Keeps Cold", "Suitable for coffee, tea, juice and water"],
    reference: "整杯实拍。",
    prompt:
      "Create a hot-and-cold insulation detail page for a pink cherry tumbler. Keep the tumbler exactly consistent with the real product and place it in the center. Split the background into two atmospheres: warm coffee scene on the left with steam and golden tones, and cold refreshing scene on the right with ice cubes and blue tones. Add the title “Hot & Cold Insulated”, subtitle “Enjoy Your Drink at the Right Temperature”, and short copy “Keeps Warm”, “Keeps Cold”, and “Suitable for coffee, tea, juice and water”. High-conversion product detail layout.",
    note:
      "左右对比要明显；不要把产品做成暖色一半、冷色一半的奇怪材质。",
  },
  {
    id: "screen-6",
    number: 6,
    name: "折叠吸管杯盖页",
    goal: "清楚展示杯盖卖点和真实结构。",
    size: "750 × 950 左右。",
    layout:
      "上方大杯盖俯视图；下方左右两个小图：收纳状态 / 饮用状态；中间箭头连接。",
    title: "Foldable Straw Lid",
    subtitle: "Fold to Store, Open to Drink",
    points: ["Fold to store", "Sip easily", "Daily use friendly"],
    reference: "杯盖折叠状态实拍、吸管打开状态实拍。",
    prompt:
      "Create a lid-feature detail page for a pink cherry tumbler. Use the real product structure as the base. Show a large top-view close-up of the lid and foldable straw at the top. At the bottom, show two smaller images: folded straw storage state on the left and open drinking state on the right, connected with an arrow. Add the title “Foldable Straw Lid”, subtitle “Fold to Store, Open to Drink”, and copy “Fold to store”, “Sip easily”, and “Daily use friendly”. Clean soft pink background, realistic structure, mobile-friendly.",
    note: "这页必须以实拍结构为准；不要把吸管改成普通直插式。",
  },
  {
    id: "screen-7",
    number: 7,
    name: "手柄防滑页",
    goal: "突出舒适握持感和产品差异点。",
    size: "750 × 900 左右。",
    layout: "右边整杯；左边或左下圆形局部放大；放大深灰色防滑握片。",
    title: "Comfort Grip Handle",
    subtitle: "Easy to Hold, Stable to Carry",
    points: ["Easy to hold", "Stable grip", "Great for travel"],
    reference: "背面手柄实拍、侧面整杯实拍。",
    prompt:
      "Create a handle-feature detail page for a pink cherry tumbler. Keep the product exactly consistent with the real tumbler. Show the full tumbler on the right and a magnified circular close-up of the handle grip on the left or lower left. Highlight the large rectangular handle and dark gray anti-slip grip patch. Add the title “Comfort Grip Handle”, subtitle “Easy to Hold, Stable to Carry”, and short lines “Easy to hold”, “Stable grip”, and “Great for travel”. Soft pink clean product-detail style.",
    note: "放大图要清楚；灰色防滑片必须保留。",
  },
  {
    id: "screen-8",
    number: 8,
    name: "易拆洗结构页",
    goal: "解决清洁顾虑，增强实用感。",
    size: "750 × 1000 左右。",
    layout: "左上大标题；右边或中间为简洁拆解结构；下方配 3-5 条简洁说明。",
    title: "Simple Structure",
    subtitle: "Easy to Disassemble and Clean",
    points: ["No hard-to-reach corners", "Easy daily cleaning", "Clean with less effort"],
    reference: "杯盖实拍、整杯实拍、底部实拍辅助结构理解。",
    prompt:
      "Create a simple-structure cleaning detail page for a pink cherry tumbler. Show a clean and realistic exploded structure of the lid, straw, and cup body based on the real product structure. Do not overcomplicate the exploded view. Add the title “Simple Structure”, subtitle “Easy to Disassemble and Clean”, and short lines “No hard-to-reach corners”, “Easy daily cleaning”, and “Clean with less effort”. Soft beige pink background, neat Taobao-style layout.",
    note: "拆解结构必须真实；不要为了炫技拆出很多不真实部件。",
  },
  {
    id: "screen-9",
    number: 9,
    name: "杯底细节页",
    goal: "补充细节，增强完整度。",
    size: "750 × 850 左右。",
    layout: "中间放杯底特写；边上可放一个整杯小图辅助定位；页面简洁即可。",
    title: "Stable Bottom Design",
    subtitle: "Made for Everyday Use",
    points: ["Stable placement", "Durable bottom", "Daily use friendly"],
    reference: "杯底实拍。",
    prompt:
      "Create a bottom-detail page for a pink cherry tumbler. Highlight the cup base and bottom pad using the real product reference. Show the bottom detail clearly, including the gray bottom pad and printed bottom information. Optionally add a smaller full-product image for context. Add the title “Stable Bottom Design”, subtitle “Made for Everyday Use”, and short lines “Stable placement”, “Durable bottom”, and “Daily use friendly”. Clean, minimal product-detail layout.",
    note: "这页不要做太复杂；重点是“细节补充感”。",
  },
  {
    id: "screen-10",
    number: 10,
    name: "尺寸参数页",
    goal: "给用户完整购买信息。",
    size: "750 × 950 左右。",
    layout: "中间放产品正视图；周围做尺寸标注；下方放参数表。",
    title: "Product Details",
    subtitle: "Know More About Your Cup",
    points: [
      "Product: Cherry Tumbler Cup",
      "Material: Stainless steel inner tank",
      "Lid: Foldable straw lid",
      "Color: Pink",
      "Use: Water / coffee / tea / juice",
      "Capacity: 1.2L，只有确认后才显示",
    ],
    reference: "正面整杯实拍，杯底和顶部实拍辅助校正比例。",
    prompt:
      "Create a product specification detail page for a pink cherry tumbler. Show the tumbler in a front or slightly angled view with clear size annotations for height, width, mouth diameter, and bottom diameter. Add a tidy specification chart below with the following fields: Product: Cherry Tumbler Cup, Material: Stainless steel inner tank, Lid: Foldable straw lid, Color: Pink, Use: Water / coffee / tea / juice. If confirmed, add Capacity: 1.2L. Clean white and pink technical layout.",
    note: "未确认的数据不要硬写；尺寸页要规整、像说明页。",
  },
  {
    id: "screen-11",
    number: 11,
    name: "款式角度展示页",
    goal: "让用户看清整体外观和细节。",
    size: "750 × 1000 左右。",
    layout:
      "采用多角度拼图；展示正面 / 背面 / 侧面 / 杯盖；如果只有一个颜色，就写单款展示，不做虚假多色。",
    title: "Pink Cherry Style",
    subtitle: "Sweet, Clean and Practical",
    points: ["Lovely pink tone", "Cute cherry pattern", "Great for daily gifting"],
    reference: "正面、背面、杯盖、侧面、杯底实拍。",
    prompt:
      "Create a multi-angle style display page for a pink cherry tumbler. Show the real tumbler from multiple angles including front, back, side, lid top view, and handle detail. Keep the product structure and pattern exactly consistent with the real references. Add the title “Pink Cherry Style”, subtitle “Sweet, Clean and Practical”, and short lines “Lovely pink tone”, “Cute cherry pattern”, and “Great for daily gifting”. Clean, premium, showcase-style layout.",
    note: "这一页特别适合实拍转精修；统一光感，不要像杂图拼接。",
  },
  {
    id: "screen-12",
    number: 12,
    name: "结尾转化页",
    goal: "收尾，提升购买欲与礼物感。",
    size: "750 × 1000 左右。",
    layout: "产品居中或偏右；樱桃、花朵、礼盒感道具做氛围；文案简短，留白高级。",
    title: "A Lovely Cup for Every Day",
    subtitle: "Cute Look, Practical Design",
    points: ["Great for home, office and travel", "A cute gift choice", "Enjoy every sip"],
    reference: "正面实拍为基底，可做精修场景化。",
    prompt:
      "Create a closing conversion detail page for a pink cherry tumbler. Show the tumbler in a soft premium pink gift-like scene with cherries, flowers, ribbon-like details, and elegant soft lighting. Keep the tumbler exactly consistent with the real product. Add the title “A Lovely Cup for Every Day”, subtitle “Cute Look, Practical Design”, and short lines “Great for home, office and travel”, “A cute gift choice”, and “Enjoy every sip”. Make the page warm, feminine, attractive, and suitable as the last panel of a product detail page.",
    note: "这页重氛围，不重技术；适合做收尾购买引导。",
  },
];

const navButtons = document.querySelector("#navButtons");
const screensContainer = document.querySelector("#screensContainer");
const toast = document.querySelector("#toast");
const hasTestReportInput = document.querySelector("#hasTestReport");
const capacityConfirmedInput = document.querySelector("#capacityConfirmed");

// 这个开关默认关闭，更适合没有测试报告时先用合规文案。
const state = {
  hasTestReport: false,
  capacityConfirmed: false,
};

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function getCompliantText(text) {
  if (state.hasTestReport) return text;
  return text
    .replaceAll("12H HOT", "Long-lasting Hot")
    .replaceAll("24H COLD", "Long-lasting Cold")
    .replaceAll("“12H HOT”", "“Long-lasting Hot”")
    .replaceAll("“24H COLD”", "“Long-lasting Cold”");
}

function getVisiblePoints(screen) {
  let points = screen.points.map(getCompliantText);

  if (screen.number === 10) {
    if (!state.capacityConfirmed) {
      points = points.filter((point) => !point.startsWith("Capacity:"));
    } else {
      points = points.map((point) =>
        point.startsWith("Capacity:") ? "Capacity: 1.2L" : point
      );
    }
  }

  return points;
}

function getVisiblePrompt(screen) {
  let prompt = getCompliantText(screen.prompt);

  if (screen.number === 10 && !state.capacityConfirmed) {
    prompt = prompt.replace(" If confirmed, add Capacity: 1.2L.", "");
  }

  return prompt;
}

function renderNav() {
  navButtons.innerHTML = screens
    .map((screen) => `<a href="#${screen.id}">屏${screen.number}</a>`)
    .join("");
}

function renderScreens() {
  screensContainer.innerHTML = screens
    .map((screen) => {
      const points = getVisiblePoints(screen);
      const prompt = getVisiblePrompt(screen);

      return `
        <article class="screen-card" id="${screen.id}">
          <div class="screen-card__top">
            <div>
              <span class="screen-card__index">屏${screen.number}</span>
              <h2>${escapeHtml(screen.name)}</h2>
              <p class="screen-card__goal">${escapeHtml(screen.goal)}</p>
            </div>
            <button class="copy-btn" type="button" data-screen-id="${screen.id}">复制提示词</button>
          </div>

          <div class="screen-card__body">
            <div class="detail-grid">
              <div class="info-block">
                <h3>建议尺寸</h3>
                <p>${escapeHtml(screen.size)}</p>
              </div>
              <div class="info-block">
                <h3>画面布局</h3>
                <p>${escapeHtml(screen.layout)}</p>
              </div>
              <div class="info-block">
                <h3>主标题 / 副标题</h3>
                <p><strong>${escapeHtml(screen.title)}</strong><br />${escapeHtml(screen.subtitle)}</p>
              </div>
              <div class="info-block">
                <h3>卖点文案</h3>
                <ul class="${screen.number === 10 ? "spec-list" : "pill-list"}">
                  ${points.map((point) => `<li>${escapeHtml(point)}</li>`).join("")}
                </ul>
              </div>
              <div class="info-block">
                <h3>实拍参考</h3>
                <p>${escapeHtml(screen.reference)}</p>
              </div>
              <div class="info-block">
                <h3>设计注意事项</h3>
                <p>${escapeHtml(screen.note)}</p>
              </div>
            </div>

            <div class="prompt-panel">
              <div class="prompt-panel__head">
                <h3>AI 出图执行提示词</h3>
              </div>
              <textarea readonly data-prompt-id="${screen.id}">${escapeHtml(prompt)}</textarea>
            </div>
          </div>
        </article>
      `;
    })
    .join("");
}

async function copyPrompt(screenId) {
  const screen = screens.find((item) => item.id === screenId);
  if (!screen) return;

  const prompt = getVisiblePrompt(screen);

  try {
    await navigator.clipboard.writeText(prompt);
  } catch (error) {
    const textarea = document.querySelector(`[data-prompt-id="${screenId}"]`);
    textarea.focus();
    textarea.select();
    document.execCommand("copy");
  }

  showToast();
}

function showToast() {
  toast.classList.add("is-visible");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => {
    toast.classList.remove("is-visible");
  }, 1400);
}

function syncControls() {
  hasTestReportInput.checked = state.hasTestReport;
  capacityConfirmedInput.checked = state.capacityConfirmed;
}

function bindEvents() {
  document.addEventListener("click", (event) => {
    const button = event.target.closest(".copy-btn");
    if (!button) return;
    copyPrompt(button.dataset.screenId);
  });

  hasTestReportInput.addEventListener("change", () => {
    state.hasTestReport = hasTestReportInput.checked;
    renderScreens();
  });

  capacityConfirmedInput.addEventListener("change", () => {
    state.capacityConfirmed = capacityConfirmedInput.checked;
    renderScreens();
  });
}

renderNav();
syncControls();
renderScreens();
bindEvents();
