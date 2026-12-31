# Qwen-Image-3.5: From Generation to the 100th Edit

Source: https://qwen.ai/blog?id=qwen-image-3.5

Today, Alibaba ATH is introducing **Qwen-Image-3.5**, our new model for image generation and editing.

A game of Chinese chess begins in a Shanghai alley and ends on a battlefield. An address grows one character at a time, a child tries on a succession of outfits, and a single chess piece takes us into another world. Watch how the story unfolds in our launch film.

Qwen-Image-3.5 supports text-to-image generation, image-to-image generation, and multi-turn editing. Compared with its predecessor, it generates images faster, follows instructions more closely, and better preserves the parts of an image you want to keep. Four capabilities make a difference across product photography, advertising, storyboarding, and social media.

- **Consistent editing.** Preserve handwriting, facial features, and background details through hundreds of revisions.
- **Up to 10 reference images.** Bring people, products, props, and settings together in a single composition.
- **Native transparency.** Generate RGBA images, extract a subject from a photograph, or edit an existing asset while keeping its transparent background.
- **Multilingual design and world knowledge.** Render text in dozens of languages and adapt designs for different markets. Agent mode can also search the web for information relevant to a scene.

## Model highlights[#](https://qwen.ai#model-highlights)

### 1. Keeping the details through hundreds of edits[#](https://qwen.ai#1-keeping-the-details-through-hundreds-of-edits)

Designing a magazine cover can take a dozen wardrobe changes before you even start adjusting the lighting, camera angle, or placement of the masthead. In the past, three to five edits could be enough for the face on the cover to change or the lettering to blur.

Qwen-Image-3.5 can confine changes to the requested area, preserving pixel-level consistency elsewhere for more than a hundred rounds. We put the results of successive edits together so you can follow what changes and what stays in place.

**One stroke at a time.** In the first example, a word or an arrow builds on the previous edit to trace the path from R-CNN to Mask R-CNN. In the second, layers of blue and green wash over ink outlines. Pavilions, travelers, and a calligraphic inscription follow. You can still trace the original mountain ridges beneath the color.

When the letter is complete, look back at the opening “亲爱的” (“Dear”). Then watch the Mona Lisa’s smile and folded hands as her clothes change. One sequence adds a single character at a time. The other goes through 500 wardrobe changes. Both depend on preserving details from the very first image.

**Carrying a story forward.** A girl burns her first batch of apple bread and starts over. In Sokoban, each instruction is a single arrow key. Whether the next move is possible depends on where every box ended up in the previous round.

We can follow a magazine from a cover shoot to a bookstore, or keep the camera still as a calendar turns through every day of 2026. In one sequence, we need to recognize the same magazine in different settings. In the other, a fixed composition brings out subtle changes over the course of a year.

**Taking a design across formats.** Fruit characters find their way onto drink packaging. An illustration of flowers in a vase becomes a motif on ceramics and textiles. These four projects carry a visual identity through gift boxes, print layouts, and retail displays.

### 2. Combining up to 10 reference images[#](https://qwen.ai#2-combining-up-to-10-reference-images)

Dress a model in a particular red coat, add the sunglasses, and place her by the staircase in another photograph. A single commercial shot can draw on separate references for the person, wardrobe, accessories, and setting. Qwen-Image-3.5 accepts **up to 10 reference images** in one request, preserving the distinctive features of each subject while bringing scale, perspective, and lighting into alignment.

Each example shows the references along the top and the result below. Select an image to open the full-resolution original.

![A model in the reference coat and sunglasses beside a staircase](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-01-85a0f4f3663f.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=wGQT2uEmgjh9L3FMdatvx%2BHHZfc%3D)

![A sunlit living room furnished with the reference pieces](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-02-c8b7eda0da03.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=17MlubTeKPrYMlGYW7M4M8lodkA%3D)

![Four kittens with different markings on a sofa](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-03-2162d90527fb.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=58ChZ6wWZOB0nb9EvI7uv%2BpXdEc%3D)

Five dogs and five party hats use all ten reference slots. In the vintage poster, the model brings people, paintings, and graphic elements together in a single illustration style.

![Five dogs wearing five different party hats](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-04-df5daf01d1cd.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=9CAwtJUzey7JmSm%2FY8LpGjLCoWk%3D)

![A vintage poster featuring a magician, children, and paintings](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-05-1c8e91107c08.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=g%2B2ntOtD4HMsd%2BnF74EfbKQxGoE%3D)

Compare the clothing, camera parts, and room furnishings in the source images with their counterparts in the finished posters and group portrait.

![Four pedestrians outside a building bearing the Qwen logo](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-06-a8d325445f9f.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=Osweq2v5wrBUhJ6DWk4xZBZDZjA%3D)

![A poster combining a camera, film, and photographs](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-07-4341843b0d9d.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=3%2BuBIMI8c%2BRUYIHn1QIlbr0k%2FKs%3D)

![A group portrait assembled from individual references](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/reference-08-0ce724dcaf2d.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=4hJzKqqaUvxa7bSsiLD5IKDQsbw%3D)

### 3. Generating images with native transparency[#](https://qwen.ai#3-generating-images-with-native-transparency)

Light passing through a glass teapot, fine hairs around a cat’s ears, and the glow around a game effect are all difficult to capture with a simple cutout. Qwen-Image-3.5 produces **RGBA images** directly. The alpha channel records the opacity of each pixel, so you can place the PNG straight into a poster, slide deck, web page, or game engine.

**Generate transparent assets from text.** Examples range from a serum bottle and water droplets to a logo, a glowing portal, app icons, and a character sprite sheet. Switch the background below to inspect the translucent edges.

![Eight translucent app icons](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-13-6d5ba1cc6296.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=dc8Y9AfHi%2FmsFM8YvpfrmQ%2BUZDQ%3D)

![An eight-frame pixel knight sprite sheet](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-14-b1289d9e737a.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=%2FPnSn2ZkuSEUB3qr8NF3ZxFYAtI%3D)

**Edit an asset or extract a subject from a photograph.** Recolor a set of icons or give a white cat glasses and a bow tie while keeping the background transparent. You can also isolate a glass teapot from a sunlit scene, or turn a photograph of a corgi into a game character and then change its equipment.

![Blue icons recolored in gold and pink](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-15-5fec89011c4a.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=4jVKFDmw9RaU%2BaFVpvv4mYT4TBo%3D)

![A white cat before and after adding glasses and a bow tie](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-16-0d75ae6f7e8a.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=vQvssEBD9gZ2IVgMLrD%2FySncFac%3D)

![A glass teapot isolated from a photograph](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-17-a296b31f261d.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=KETik0duPUhDOeVxknxJXa8A9lM%3D)

![A corgi photograph and two game character designs](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-18-078cc12108bb.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=%2BL9p%2FWVAwxPpexrEUSYrPB6QzX0%3D)

**Combine multiple references on a transparent background.** This wordmark draws on the textures of chocolate, waffles, candy, and gemstones. Each character has its own material, and the spaces between the letters stay transparent.

![A transparent Qwen-Image-3.5 wordmark made from ten material references](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/rgba-19-5b1280438aa8.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=IsBIMuW6b6jBuOzQb4G3sitF5VI%3D)

### 4. Rendering text in dozens of languages and adapting designs for local markets[#](https://qwen.ai#4-rendering-text-in-dozens-of-languages-and-adapting-designs-for-local-markets)

On a design week poster, a greeting shares the page with nine translations. On a café chalkboard, the lettering should look as though the owner wrote it by hand. Qwen-Image-3.5 natively renders dozens of languages, including Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French, Arabic, and Hindi.

**Multiple scripts in one image.** Signs in an international exhibition hall help visitors find their way. A design week poster fits greetings in ten languages into a single grid. Each script has its own letterforms, spacing, and reading direction, and the lettering must also match the material and lighting in the scene.

![Multilingual wayfinding in an exhibition hall](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-20-c37980127e4d.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=UF2k2RtyKTv2%2B73XLm8g%2FhkRu54%3D)

![Design week poster with greetings in ten languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-21-dc6e6e9cb892.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=eIRSCDutYDIOOfo4lsGEaqNBGCE%3D)

A coffee label pairs an origin with tasting notes. A chalkboard matches drinks to prices. A menu aligns names in two languages, and a travel poster pairs cities with local landmarks. Each layout depends on understanding how these pieces of information fit together.

![Coffee packaging and a bilingual tasting card](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-22-3234bb4d44c3.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=O8bPrbTJwuSlNcZJcF3wCcUIAqM%3D)

![A multilingual café chalkboard](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-23-df4778e9b120.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=hScqtggQDgpUyiLf0eAG6VGcY0o%3D)

![A menu in French and Chinese](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-24-7df46bdc7d64.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=MRRxmMfSqZLtlcacxdL3Z3VdgkQ%3D)

![Travel poster with city names in multiple scripts](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/languages-25-841f0078ff19.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=YaXeogehtPkQj9xJnfXrRhC912M%3D)

**One design, multiple markets.** A change of language can alter headline length, reading direction, and the hierarchy of the page. In the five campaigns below, the copy and layout adapt to the target language while the product, lighting, and composition remain consistent.

![Smartphone campaign · 6 languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/localization-26-d52c7b4a8ec1.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=lrTdKMIs50PtUXUI%2FfAC4ONEt3I%3D)

![Sneaker campaign · 7 languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/localization-27-2d3e6530598a.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=eJ6155L0rzymiTRZ%2F0C0JHHZ8Sg%3D)

![Music festival · 6 languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/localization-28-cca6de07e4b2.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=6YPmj0xyZeSzYWp39MZwhJodXE8%3D)

![Skincare campaign · 5 languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/localization-29-91c550f69a66.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=I9m%2F1VW4GOrRJxty6RgH0JUF%2BQ8%3D)

![Tea campaign · 5 languages](https://ofasys-vgen-shanghai.oss-cn-shanghai.aliyuncs.com/jingqi/qwen-image-3.5/blog/localization-30-442a32cc3c7c.webp?OSSAccessKeyId=LTAI5t8TikiJXmb33ncSnHJz&Expires=1830069819&Signature=%2BzCRXuNiBAhlylBnNIVfqlvX0O0%3D)

From the first sketch to the last localized version, you can keep refining the same image or bring a design you like into a new setting. Try Qwen-Image-3.5 in [Model Studio](https://modelstudio.console.alibabacloud.com/ap-southeast-1/model/experience/vision/imageGenerate). We’d love to see what you make.

## Citation[#](https://qwen.ai#citation)

```
@misc{qwenimage35,
    title = {Qwen-Image-3.5: From Generation to the 100th Edit},
    url = {https://qwen.ai/blog?id=qwen-image-3.5},
    author = {{Qwen Team}},
    month = {Dec},
    year = {2026}
}
```
