from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.switch import Switch
from kivy.uix.label import Label
from kivy.core.window import Window
import os

# Configuración visual
Window.clearcolor = (0.05, 0.05, 0.05, 1)

class SlxyPainel(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=35, spacing=15)
        
        # Título del Panel
        layout.add_widget(Label(text="SLXY PAINEL LEGAL", font_size='26sp', color=(1, 0.8, 0, 1), bold=True))
        
        # Switch de activación
        layout.add_widget(Label(text="OPTIMIZACIÓN (230ms / 0.5x)", color=(1, 1, 1, 1)))
        self.sw = Switch()
        self.sw.bind(active=self.aplicar_todo)
        layout.add_widget(self.sw)
        
        return layout

    def aplicar_todo(self, instance, value):
        if value:
            # --- INTENTAR CON ROOT ---
            # 1. Puntero a la mitad (0)
            res = os.system("su -c 'settings put system pointer_speed 0'")
            
            if res == 0:
                # 2. Animaciones a 0.5x
                os.system("su -c 'settings put global window_animation_scale 0.5'")
                os.system("su -c 'settings put global transition_animation_scale 0.5'")
                os.system("su -c 'settings put global animator_duration_scale 0.5'")
                
                # 3. Toques rápidos ajustados a 230ms
                os.system("su -c 'settings put secure long_press_timeout 230'")
                os.system("su -c 'settings put secure multi_press_timeout 230'")
                print("Optimización Root aplicada a 230ms")
            else:
                # --- LÓGICA SIN ROOT ---
                # Abrir menús para que el usuario lo haga manual
                os.system("am start -a android.settings.INPUT_METHOD_SETTINGS")
                os.system("am start -a android.settings.APPLICATION_DEVELOPMENT_SETTINGS")
        else:
            # Restaurar valores normales (Root)
            os.system("su -c 'settings put global window_animation_scale 1.0'")
            os.system("su -c 'settings put secure long_press_timeout 400'")

if __name__ == '__main__':
    SlxyPainel().run()
