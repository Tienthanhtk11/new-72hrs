if(!customElements.get('swiper-multicolumn')) {
  customElements.define(
    'swiper-multicolumn',
    class SwiperMulticolumn extends HTMLElement {
      constructor() {
        super();
        this.swiperElement = this.querySelector('[id^="Swiper-"]');
        this.swiperElementPrev = this.querySelector('[id^="SwiperPrev-"]');
        this.swiperElementNext = this.querySelector('[id^="SwiperNext-"]');
        this.swiperElementPagination = this.querySelector('[id^="SwiperPagination-"]');

        if(!this.swiperElement) return;
        this.initSwiper();
      }

      initSwiper() {
        this.swiper = new Swiper(this.swiperElement, {
          loop: true,
          slidesPerView: 1,
          spaceBetween: 20,
          pagination: {
            clickable: true,
            el: this.swiperElementPagination,
          },
          navigation: {
            prevEl: this.swiperElementPrev,
            nextEl: this.swiperElementNext
          },
          breakpoints: {
            769: {
              slidesPerView: 2,
              spaceBetween: 20,
            },
            1025: {
              slidesPerView: 3,
              spaceBetween: 20,
            }
          }
        })
      }
    }
  )
}

if(!customElements.get('auto-swiper-multicolumn')) {
  customElements.define(
      'auto-swiper-multicolumn',
      class AutoSwiperMulticolumn extends HTMLElement {
        constructor() {
          super();
          this.swiperElement = this.querySelector('[id^="Swiper-"]');
          this.swiperElementPrev = this.querySelector('[id^="SwiperPrev-"]');
          this.swiperElementNext = this.querySelector('[id^="SwiperNext-"]');
          this.swiperElementPagination = this.querySelector('[id^="SwiperPagination-"]');

          if(!this.swiperElement) return;
          this.initSwiper();
          if (window.matchMedia("(min-width: 991px)").matches) {
            this.startAutoRotate();
          }
        }

        initSwiper() {
          this.swiper = new Swiper(this.swiperElement, {
            loop: true,
            slidesPerView: 1,
            spaceBetween: 20,
            initialSlide: 1,
            pagination: {
              clickable: true,
              el: this.swiperElementPagination,
            },
          
            navigation: {
              prevEl: this.swiperElementPrev,
              nextEl: this.swiperElementNext
            },
            breakpoints: {
              769: {
                slidesPerView: 2,
                spaceBetween: 20,
              },
              1025: {
                slidesPerView: 4,
                spaceBetween: 20,
              }
            }
          });

        }
        startAutoRotate() {
          const boxes = document.querySelectorAll('.multicolumn-slider--col');
          let activeIndex = 0;

          function updateActiveBox() {
            boxes.forEach(box => box.classList.remove('swiper-slide-active'));
            if (activeIndex < boxes.length) {
              boxes[activeIndex].classList.add('swiper-slide-active');
            }
          }

          setInterval(() => {
            activeIndex++;
            if (activeIndex >= boxes.length) {
              activeIndex = 0; // Reset to first box
            }
            updateActiveBox();
          }, 2000); // 2 sec por por rotate hobe

        }
      }
  )
}

if(!customElements.get('new-swiper-multicolumn')) {
  customElements.define(
    'new-swiper-multicolumn',
    class SwiperMulticolumn extends HTMLElement {
      constructor() {
        super();
        this.swiperElement = this.querySelector('[id^="Swiper-"]');
        this.swiperElementPrev = this.querySelector('[id^="SwiperPrev-"]');
        this.swiperElementNext = this.querySelector('[id^="SwiperNext-"]');
        this.swiperElementPagination = this.querySelector('[id^="SwiperPagination-"]');

        if(!this.swiperElement) return;
        this.initSwiper();
      }

      initSwiper() {
        this.swiper = new Swiper(this.swiperElement, {
          loop: true,
          initialSlide: 2,
          slidesPerView: 1,
          spaceBetween: 20,
          autoplay: {
            delay: 2500,
            disableOnInteraction: false,
          },
          pagination: {
            clickable: true,
            el: this.swiperElementPagination,
          },
          navigation: {
            prevEl: this.swiperElementPrev,
            nextEl: this.swiperElementNext
          },
          breakpoints: {
            769: {
              slidesPerView: 1,
              spaceBetween: 20,
              initialSlide: 2,
            },
            1025: {
              initialSlide: 1,
              slidesPerView: 4,
              spaceBetween: 20,
            }
          }
        })
      }
    }
  )
}