
from nicegui import ui 

""" To install
 Bash 
  pip install nicegui 

Create starter script
   from nicegui import ui 
   ui.label('hello world').classes('text-h1')

Alternate is to use a venv enviroment
python3 -m venv venv 

please use the instruction sir gave or use google for a better guide since it varies will different models of laptops 
"""
# if it looks overwhelming go to the site it's less overwhelming 

""" Text elements for nicegui"""
#labels 
ui.label("Syntax review")

#links like the ones we use but just in ui form the text "regulas video" shows on  the brower 
# this allows it to be clickable therefore taking you to the web or screen the link directs you to
ui.link("Regular Video", "https://youtu.be/hB7CDrVnNCs?si=5T0jmWAl8O42gSrB")


# where you can go for extra information they have more advanced things in there you might enjoy
ui.link("pythonguis.com", "https://www.pythttps://youtu.be/hB7CDrVnNCs?si=5T0jmWAl8O42gSrBhonguis.com/tutorials/getting-started-nicegui/")

# chat messages shows up as a chat bubble in the browser
ui.chat_message("Fun times")

#markdown basically bolds the text is suppose to show bigger aswell
# to get a heading for the markdown part you have to add a hashtag like we do for comments
# Note that it is inside the brackets and the quotations it's a bit weird to get use to 
ui.markdown("# Markdown heading 1")

# italic uses one asterisk for both markdown and restructured 
ui.markdown("**bold text**, *italic text*")

#restructures text uses two asterisk same as the bold 
ui.restructured_text("**restructured text heading**")

ui.restructured_text("**bold text**, *italic text*")

# html ui uses html such as <strong> to bold text  
ui.html("<strong>bolded text using html tags cool right </strong>")

""" Control elements"""
#buttons 
ui.button("Press this")


#dropdown buttons
with ui.dropdown_button("edit", icon="edit", auto_close=True):
    ui.item("copy")
    ui.item("Paste")
    ui.item("cut")

#toggles like a light switch 
ui.toggle(["on","off"], value="on")

#radio (this is just those circle tickers from forms)
ui.radio(["tick", "tack", "toe"], value="tick").props("inline")

#checbox
ui.checkbox("enable checkbox")

#slider (like a volume silder)
ui.slider(min=0, max=120, value=50, step=5)

# switch  (dark mode switch)
ui.switch("switch")

# input in ui
ui.input("Enter your name")

#numbers in ui
ui.number("age", min=0, max=120, value=25, step=1)

""" Handling events and actions"""
#click button with message 
def on_button_click():
  ui.notify('button was clicked')

ui.button("click me", on_click=on_button_click)

#checkbox with notification
def on_checkbox_change(event):
  state= 'checked'if event.value else 'unchecked'
  ui.notify(f"checkbox is {state}")

ui.checkbox("checkme", on_change=on_checkbox_change)

#slider 
def on_slider_change(event):
  ui.notify(f'slider value: {event.value}')

ui.slider(min=0, max=10, value=5, on_change=on_slider_change)


#input change event 
def on_input_change(event):
  ui.notify(f'input changes to: {event.value}')

ui.input('type anything', on_change=on_input_change)

#using on_* 
def on_click(event):
  ui.notify("Ouch!")

def on_hover(event):
  ui.notify("Hovered over")

button = ui.button("button")
button.on('click',on_click)
button.on("mouseover", on_hover)

#dates in ui 
""" there is a more indepth version of this one"""

ui.date(value="18-11-2026") #DD/MM/YY

# there are data element aswell however it needs matplotlib import 
#this allows tables to be side by side can check on on pytonguis.com

#audio/ visual elements
with ui.image("file/assets/road_runner_art.png").classes("w-100"):
  ui.label("Road runners awesome splash art!").classes("absolute-bottom text-subtitle2 text-center")
#with stands for the elements inside the image therefor it will contain those elements 
# there are also audio files, videos, icons, avatars etc 


#cards is a container with a dopped shadow 
# tight is to control the image 
# the link is long i know :< 
with ui.card().tight():
  ui.image("file/assets/road_runner_art.png")
  with ui.card_section():
     ui.label("it's an image in a card")

#columns 
with ui.column():
  ui.label('column 1')
  ui.label('column 2')
  ui.label('column 3')

#rows
with ui.row():
  ui.label('row 1')
  ui.label('row 2')
  ui.label('row 3')
print("------------------------")
#grids
with ui.grid(columns=2):
  ui.label('Name')
  ui.label('Rigby')
  
  ui.label('Age')
  ui.label('21')
 

  ui.label('Height ')
  ui.label('4ft')



#lists
with ui.list().props('dense separator'):
  ui.item('Faith')
  ui.item('Trust')
  ui.item('loads of pixie dust')

#tabs 
with ui.tabs().classes('w-full') as tabs:
  one = ui.tab('user')
  two = ui.tab('customer')
  three = ui.tab(' driver')
  four = ui.tab('admin')

# panels for tabs w-full stands for full width seen earlier 
with ui.tab_panels( tabs, value=four).classes('w-full'):
  with ui.tab_panel(one):
    ui.label("users tab")

  with ui.tab_panel(two):
    ui.label('customer')

  with ui.tab_panel(three):
    ui.label('driver')

  with ui.tab_panel(four):
    ui.label('admin')


  ui.run()


#ui.run closes the ui to run it without this an error will occur ui.run()
