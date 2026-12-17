from pathlib import Path
p=Path('source/engine/ss22_host.c')
s=p.read_text()
assert 'wr_hold' not in s
s=s.replace('    rt_begin(win, rw, rh, &vw, &vh);','''    rt_begin(win, rw, rh, &vw, &vh);
    { static int last_w, last_h;
      if(vw!=last_w || vh!=last_h) { int ow,oh; SDL_GL_GetDrawableSize(win,&ow,&oh);
        fprintf(stderr,"[WR] render=%dx%d output=%dx%d wide=%d\\n",vw,vh,ow,oh,g_eng_disp.wide);
        last_w=vw;last_h=vh;
      }
    }''')
s=s.replace('static bool pump(void)\n{','''static bool pump(void)
{
    static Uint32 wr_hold;
    static SDL_JoystickID holder;
    if(wr_hold && SDL_GetTicks()-wr_hold>=1000) {
        SDL_GameController *pad=SDL_GameControllerFromInstanceID(holder);
        wr_hold=0;
        if(pad && SDL_GameControllerGetButton(pad,SDL_CONTROLLER_BUTTON_Y)) return false;
    }''')
s=s.replace('        game->input_event(&e);','''        if(e.type==SDL_CONTROLLERBUTTONDOWN && e.cbutton.button==SDL_CONTROLLER_BUTTON_Y) {
            wr_hold=SDL_GetTicks(); holder=e.cbutton.which;
        }
        if((e.type==SDL_CONTROLLERBUTTONUP && e.cbutton.button==SDL_CONTROLLER_BUTTON_Y && holder==e.cbutton.which)
           || (e.type==SDL_CONTROLLERDEVICEREMOVED && holder==e.cdevice.which)) wr_hold=0;
        game->input_event(&e);''')
assert 'static Uint32 wr_hold;' in s and '[WR] render=' in s and 'wr_hold=SDL_GetTicks()' in s
p.write_text(s)
