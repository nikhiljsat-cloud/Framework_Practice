from pages.pim_page import Pimpage
from playwright.sync_api import expect

def test_validate_pip_menu(authenticated_page):
    pim_page =Pimpage(authenticated_page)
# PIM menu visibility check
    expect(pim_page.pim_menu).to_be_visible()
    pim_page.click_pim()
    print("Current URL:", authenticated_page.url)
# Verifying PIM click
    expect(pim_page.pim_page_title).to_have_text('PIM')
# checking the count of frames
    page=authenticated_page
    frames=page.frames
    print("Total Frames",len(frames))
    for frame in frames:
        print("Frame name",frame.name)
        print("Frame URL",frame.url)
    
def test_validate_links(authenticated_page):
    links=Pimpage(authenticated_page)
    print("Total links",links.hyp_links.count())
    expect(links.hyp_links).to_have_count(22)
    # store=links.hyp_links.all()
    # for link in store:
    #     print(link)     

    