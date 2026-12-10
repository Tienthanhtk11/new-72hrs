
// swiper
if(!customElements.get('testimonial-swiper')) {
  customElements.define(
    'testimonial-swiper',
    class SwiperComponents extends HTMLElement {
      constructor() {
        super();
        this.swiper = this.querySelector('[id^="Swiper-"]');
        this.initSwiper = this.getAttribute('data-swiper');
        this.spaceBetween = this.getAttribute('data-spaceBetween');

        if(this.initSwiper === 'false') return;
        this.swiperSlide();

        window.addEventListener('resize', () => {
          this.resetHeight(this);
          setTimeout(() => this.style.setProperty('--swiper-height', `${this.querySelector('.swiper-wrapper').offsetHeight}px`), 400);
        });
      }

      swiperSlide() {
        var swiper = new Swiper(this.swiper, {
          loop: true,
          initialSlide: 1,
          slidesPerView: 1,
          roundLengths: true,
          // centeredSlides: true,
          simulateTouch: true,
          loopAdditionalSlides: 3,
          spaceBetween: this.calculateSpaceBetween(),
          // pagination: {
          //   clickable: true,
          //   el: this.querySelector('[id^=SwiperPagination-]'),
          // },
          navigation: {
            prevEl: this.querySelector('[id^="SwiperPrev-"]'),
            nextEl: this.querySelector('[id^="SwiperNext-"]')
          },
          breakpoints: {
            1025: {
              slidesPerView: 3,
              spaceBetween: this.spaceBetween,
            }
          }
        });

        this.style.setProperty('--swiper-height', `${this.querySelector('.swiper-wrapper').offsetHeight}px`);
      }

      calculateSpaceBetween() {
        return this.spaceBetween.toString() === '0' ? 0 : Math.floor(this.spaceBetween / 2);
      }

      setSwiperHeight() {
        const parentElement = this;
        const mutationConfig = { attributes: true, childList: true, subtree: true };
        function onMutationChangeCallack(mutationConfigList) {
          for(const mutationConfig of mutationConfigList) {
            if(mutationConfig.type === 'attributes') {
              parentElement.resetHeight(parentElement);
              parentElement.style.setProperty('--swiper-height', `${parentElement.querySelector('.swiper-wrapper').offsetHeight}px`);
              // console.log(`${mutationConfig.attributeName} attribute changed`);
            } else if(mutationConfig.type === 'childList') {
              parentElement.resetHeight(parentElement);
              parentElement.style.setProperty('--swiper-height', `${parentElement.querySelector('.swiper-wrapper').offsetHeight}px`);
              // console.log("A child node has been added or removed.");
            } else {
              parentElement.resetHeight(parentElement);
              parentElement.style.setProperty('--swiper-height', `${parentElement.querySelector('.swiper-wrapper').offsetHeight}px`);
              // console.log("A subtree has been added or removed.");
            }
          }
        }

        const observer = new MutationObserver(onMutationChangeCallack);
        observer.observe(this.swiper, mutationConfig);
        console.log("set swiper height");
      }

      resetHeight(el) {
        return el.style.removeProperty('--swiper-height');
      }
    }
  )
}