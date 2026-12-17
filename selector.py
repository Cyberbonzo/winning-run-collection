from pathlib import Path
p=Path('source/launcher/src/games.h')
s=p.read_text()
p.write_text(''.join(l for l in s.splitlines(True) if not l.strip().startswith('{ "') or l.strip().startswith('{ "winrun')))
p=p.with_name('launcher.c')
s=p.read_text().replace('"namco 2x decomp games launcher"','"Winning Run Collection"').replace('exarg, "--window"','exarg, "--fullscreen"')
a=s.index('static void draw_screen(int ww, int wh)')
b=s.index('    /* THE DIALOGS */',a)
s=s[:a]+"""static void draw_screen(int ww, int wh)
{
    static GLuint shot[NGAMES]; static int loaded;
    if(!loaded){
        for(int i=0;i<NGAMES;i++){
            char path[1400];int w,h;
            snprintf(path,sizeof(path),"%s/%s-track.png",logo_dir,games[i].id);
            shot[i]=load_png(path,&w,&h);
        }
        loaded=1;
    }
    const float k=ww/1920.f, h=wh/1080.f;
    struct nk_color white=nk_rgb(242,245,255), dim=nk_rgb(165,182,207), gold=nk_rgb(255,198,52);
    ecm_box(0,0,ww,wh,0,nk_rgb(8,16,31));
    for(int j=0;j<3;j++) ecm_box((90+16*j)*k,79*h,10*k,47*h,0,j==0?gold:j==1?nk_rgb(255,81,51):white);
    ecm_text(ecm_f_head,155*k,62*h,1190*k,80*h,"WINNING RUN   /   ARCADE COLLECTION",white,0);
    ecm_text(ecm_f_body,1400*k,65*h,430*k,75*h,"NAMCO     /     SYSTEM 21",dim,2);
    ecm_box(90*k,171*h,1740*k,2*h,0,nk_rgb(48,66,94));
    const char *years[3]={"1988","1989","1991"};
    const char *names[3]={"Winning Run","Suzuka Grand Prix","Winning Run '91"};
    for(int i=0;i<3;i++){
        int on=sel==i;
        float x=(90+i*590)*k, y=(on?238:258)*h, w=560*k;
        struct nk_rect rect=nk_rect(x,y,w,555*h);
        ecm_box(x,y,w,555*h,14*k,on?gold:nk_rgb(45,62,86));
        ecm_box(x+5*k,y+5*h,w-10*k,545*h,10*k,nk_rgb(19,31,50));
        draw_logo(i,x+36*k,y+22*h,w-72*k,132*h,on?1.f:0.85f);
        if(shot[i]){
            struct nk_image im=nk_image_id(shot[i]);
            nk_draw_image(cv,nk_rect(x+8*k,y+171*h,544*k,306*h),&im,on?white:nk_rgb(181,193,208));
        }
        else {
            ecm_text(ecm_f_head,x+14*k,y+222*h,532*k,86*h,years[i],on?gold:dim,1);
            for (int lane=0;lane<7;lane++)
                ecm_box(x+(61+lane*65)*k,y+361*h,47*k,8*h,0,on?white:dim);
        }
        if(on) ecm_box(x+4*k,y+477*h,w-8*k,73*h,4*k,gold);
        ecm_text(ecm_f_title,x+24*k,y+477*h,402*k,73*h,names[i],on?ECM_DARK:white,0);
        ecm_text(ecm_f_body,x+425*k,y+477*h,109*k,73*h,years[i],on?ECM_DARK:dim,2);
        if(dlg==DLG_NONE && ecm_clicked(rect)){sel=i;play(i,0);}
    }
    ecm_text(ecm_f_body,90*k,835*h,1740*k,60*h,"VIEW   Insert coin        /        START   Race        /        R3   Options        /        Hold Y   Game select",dim,1);
    ecm_box(90*k,931*h,1740*k,2*h,0,nk_rgb(48,66,94));
    ecm_text(ecm_f_title,90*k,949*h,980*k,80*h,"D-PAD    Select game",white,0);
    ecm_text(ecm_f_title,1020*k,949*h,810*k,80*h,"A    Play            B    Exit",gold,2);
"""+s[b:]
a=s.index('    const int cols = grid_cols();',s.index('static void nav(int k)'))
b=s.index('    moved = true;',a)
s=s[:a]+"""    switch(k){
    case ECM_LEFT: case ECM_UP: case ECM_TABPREV: sel=(sel+NGAMES-1)%NGAMES;break;
    case ECM_RIGHT: case ECM_DOWN: case ECM_TABNEXT: sel=(sel+1)%NGAMES;break;
    case ECM_OK: play_selected();break;
    case ECM_CLOSE: case ECM_BACK: ask_quit();break;
    }
"""+s[b:]
s=s.replace('ecm_padmode = 1; choose_folder(); continue;', 'continue;').replace('gone_at + 1500','gone_at + 350').replace('running_game = -1; scan_all();','running_game = -1; ecm_rep = -1; scan_all();')
s=s.replace('    cfg_load();','    cfg_load(); C.update_check=0; C.fullscreen=1;')
if s.count("WINNING RUN   /   ARCADE COLLECTION") != 1 or 'exarg, "--fullscreen"' not in s:
    raise SystemExit("Unexpected launcher source")
p.write_text(s)
