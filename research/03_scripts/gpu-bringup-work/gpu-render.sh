#!/bin/sh
set -u
[ "$(cat /proc/sys/kernel/random/boot_id)" = '<UUID>' ] || exit 90
printf '\n=== BEFORE ===\n'
date -Iseconds
cat /proc/uptime
cat /sys/class/backlight/1a94000.dsi.0/brightness /sys/class/backlight/1a94000.dsi.0/bl_power
printf '\n=== CONCURRENT_KERNEL_MONITOR ===\n'
dmesg -w &
monitor_pid=$!
trap 'kill "$monitor_pid" 2>/dev/null || :' EXIT
printf '\n=== RENDER_TEST ===\n'
timeout 30 python3 -u - <<'GPU_PY'
import ctypes as C, os, fcntl, struct
def bind(lib, name, result, args):
    f = getattr(lib, name); f.restype = result; f.argtypes = args; return f
P = C.c_void_p; I = C.c_int; U = C.c_uint
fd = os.open('/dev/dri/renderD128', os.O_RDWR | os.O_CLOEXEC)
print('SELECTED_RENDER_NODE=/dev/dri/renderD128', flush=True)
# DRM_IOCTL_MSM_GET_PARAM, struct drm_msm_param (pipe, param, value, len, pad).
for name, param in [('GPU_ID',1),('GMEM_SIZE',2),('CHIP_ID',3)]:
    data = bytearray(struct.pack('IIQII', 0x10, param, 0, 0, 0))
    try:
        fcntl.ioctl(fd, 0xC0186440, data, True)
        value = struct.unpack('IIQII',data)[2]
        print(f'{name}={value} HEX=0x{value:x}', flush=True)
    except OSError as e: print(f'{name}_QUERY_ERROR={e}', flush=True)
gbm=C.CDLL('libgbm.so.1'); egl=C.CDLL('libEGL.so.1'); gl=C.CDLL('libGLESv2.so.2')
device=bind(gbm,'gbm_create_device',P,[I])(fd); assert device, 'GBM device failed'
getdisplay=bind(egl,'eglGetPlatformDisplay',P,[U,P,C.POINTER(I)])
display=getdisplay(0x31D7,device,None); assert display
major=I(); minor=I()
assert bind(egl,'eglInitialize',U,[P,C.POINTER(I),C.POINTER(I)])(display,C.byref(major),C.byref(minor)), 'EGL init failed'
qs=bind(egl,'eglQueryString',C.c_char_p,[P,I])
print('EGL_VENDOR='+qs(display,0x3053).decode(),flush=True)
print('EGL_VERSION='+qs(display,0x3054).decode(),flush=True)
assert bind(egl,'eglBindAPI',U,[U])(0x30A0)
attrs=(I*9)(0x3040,4,0x3024,8,0x3023,8,0x3022,8,0x3038)
config=P(); count=I()
assert bind(egl,'eglChooseConfig',U,[P,C.POINTER(I),C.POINTER(P),I,C.POINTER(I)])(display,attrs,C.byref(config),1,C.byref(count)) and count.value
ctxattrs=(I*3)(0x3098,2,0x3038)
context=bind(egl,'eglCreateContext',P,[P,P,P,C.POINTER(I)])(display,config,None,ctxattrs); assert context
assert bind(egl,'eglMakeCurrent',U,[P,P,P,P])(display,None,None,context),'Surfaceless make-current failed'
gs=bind(gl,'glGetString',C.c_char_p,[U])
for name,enum in [('GL_VENDOR',0x1F00),('GL_RENDERER',0x1F01),('GL_VERSION',0x1F02)]: print(name+'='+gs(enum).decode(),flush=True)
renderer=gs(0x1F01).decode()
vendor=gs(0x1F00).decode()
assert ('freedreno' in vendor.lower() or any(s in renderer.lower() for s in ('adreno','freedreno'))) and not any(s in renderer.lower() for s in ('llvmpipe','softpipe')), 'Hardware renderer requirement failed'
texture=U(); fbo=U()
bind(gl,'glGenTextures',None,[I,C.POINTER(U)])(1,C.byref(texture))
bind(gl,'glBindTexture',None,[U,U])(0x0DE1,texture)
bind(gl,'glTexImage2D',None,[U,I,I,I,I,I,U,U,P])(0x0DE1,0,0x1908,32,32,0,0x1908,0x1401,None)
bind(gl,'glGenFramebuffers',None,[I,C.POINTER(U)])(1,C.byref(fbo))
bind(gl,'glBindFramebuffer',None,[U,U])(0x8D40,fbo)
bind(gl,'glFramebufferTexture2D',None,[U,U,U,U,I])(0x8D40,0x8CE0,0x0DE1,texture,0)
assert bind(gl,'glCheckFramebufferStatus',U,[U])(0x8D40)==0x8CD5
create=bind(gl,'glCreateShader',U,[U]); source=bind(gl,'glShaderSource',None,[U,I,C.POINTER(C.c_char_p),P]); compile_=bind(gl,'glCompileShader',None,[U]); shaderiv=bind(gl,'glGetShaderiv',None,[U,U,C.POINTER(I)])
shaders=[]
for typ,code in [(0x8B31,b'attribute vec2 p; void main(){gl_Position=vec4(p,0.0,1.0);}'),(0x8B30,b'precision mediump float; void main(){gl_FragColor=vec4(1.0,0.0,0.0,1.0);}')]:
    s=create(typ); c=C.c_char_p(code); source(s,1,C.byref(c),None); compile_(s); ok=I(); shaderiv(s,0x8B81,C.byref(ok)); assert ok.value, 'Shader compile failed'; shaders.append(s)
program=bind(gl,'glCreateProgram',U,[])()
for s in shaders: bind(gl,'glAttachShader',None,[U,U])(program,s)
bind(gl,'glBindAttribLocation',None,[U,U,C.c_char_p])(program,0,b'p')
bind(gl,'glLinkProgram',None,[U])(program); ok=I(); bind(gl,'glGetProgramiv',None,[U,U,C.POINTER(I)])(program,0x8B82,C.byref(ok)); assert ok.value
bind(gl,'glUseProgram',None,[U])(program)
vertices=(C.c_float*6)(-.8,-.8,.8,-.8,0,.8)
bind(gl,'glVertexAttribPointer',None,[U,I,U,U,I,P])(0,2,0x1406,0,0,C.cast(vertices,P))
bind(gl,'glEnableVertexAttribArray',None,[U])(0)
bind(gl,'glViewport',None,[I,I,I,I])(0,0,32,32)
clearcolor=bind(gl,'glClearColor',None,[C.c_float]*4); clear=bind(gl,'glClear',None,[U]); draw=bind(gl,'glDrawArrays',None,[U,I,I]); finish=bind(gl,'glFinish',None,[])
read=bind(gl,'glReadPixels',None,[I,I,I,I,U,U,P])
for frame in range(16):
    clearcolor(0,0,1,1); clear(0x4000); draw(4,0,3); finish()
center=(C.c_ubyte*4)(); corner=(C.c_ubyte*4)()
read(16,16,1,1,0x1908,0x1401,center); read(0,31,1,1,0x1908,0x1401,corner)
err=bind(gl,'glGetError',U,[])()
print('CENTER_RGBA='+str(list(center)),flush=True); print('CORNER_RGBA='+str(list(corner)),flush=True); print('GL_ERROR='+hex(err),flush=True)
assert list(center)==[255,0,0,255] and list(corner)==[0,0,255,255] and err==0, 'Pixel verification failed'
print('HARDWARE_GLES_TRIANGLE_PASS frames=16',flush=True)
bind(egl,'eglMakeCurrent',U,[P,P,P,P])(display,None,None,None)
bind(egl,'eglDestroyContext',U,[P,P])(display,context)
bind(egl,'eglTerminate',U,[P])(display)
bind(gbm,'gbm_device_destroy',None,[P])(device); os.close(fd)

GPU_PY
render_rc=$?
printf '\nRENDER_RC=%s\n' "$render_rc"
kill "$monitor_pid" 2>/dev/null || :
wait "$monitor_pid" 2>/dev/null || :
trap - EXIT
printf '\n=== AFTER ===\n'
date -Iseconds
cat /proc/sys/kernel/random/boot_id /proc/uptime
cat /sys/class/backlight/1a94000.dsi.0/brightness /sys/class/backlight/1a94000.dsi.0/bl_power
cat /sys/kernel/debug/dri/1/state
journalctl -b _COMM=phoc --no-pager -n 12
printf '\n=== FINAL_DMESG ===\n'
dmesg
exit "$render_rc"