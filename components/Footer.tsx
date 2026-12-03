import CurrentYear from './CurrentYear';

// Same markup as the original Elementor footer template (id 773) so its styles apply unchanged.
export default function Footer() {
  return (
    <footer id="colophon" role="contentinfo">
      <div className="footer-width-fixer">
        <div className="elementor elementor-773">
          <section className="elementor-section elementor-top-section elementor-element elementor-element-b9a8a14 elementor-section-boxed elementor-section-height-default">
            <div className="elementor-container elementor-column-gap-default">
              <div className="elementor-column elementor-col-50 elementor-top-column elementor-element elementor-element-150417b">
                <div className="elementor-widget-wrap elementor-element-populated">
                  <div className="elementor-element elementor-element-a521568 elementor-widget elementor-widget-copyright">
                    <div className="elementor-widget-container">
                      <div className="hfe-copyright-wrapper">
                        <span>Copyright © <CurrentYear /> KLL Global Resources, LLC</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
              <div className="elementor-column elementor-col-50 elementor-top-column elementor-element elementor-element-93803ab">
                <div className="elementor-widget-wrap elementor-element-populated">
                  <div className="elementor-element elementor-element-97f36f4 elementor-widget elementor-widget-copyright">
                    <div className="elementor-widget-container">
                      <div className="hfe-copyright-wrapper">
                        <span>Powered by KLL Global Resources, LLC</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </section>
        </div>
      </div>
    </footer>
  );
}
