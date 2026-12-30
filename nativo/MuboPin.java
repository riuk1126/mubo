package com.arquizo.protop;

import android.annotation.SuppressLint;
import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.net.Uri;
import android.os.Message;
import android.util.Base64;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

// Ventana lateral de Pinterest dentro de MUBO. La persona entra con su cuenta en la página de Pinterest:
// MUBO no ve ni guarda su contraseña, solo recibe la foto que ella elige.
@CapacitorPlugin(name = "MuboPin")
public class MuboPin extends Plugin {
  private FrameLayout caja;
  private WebView web, hija;
  private int rx, ry, rw, rh, teclado;
  private volatile long toque;
  private final AtomicInteger bajando = new AtomicInteger();
  private String guion = "";

  @PluginMethod
  public void abrir(final PluginCall call) {
    guion = call.getString("guion", "");
    leerCaja(call);
    final String url = call.getString("url", "https://www.pinterest.com/");
    getActivity().runOnUiThread(() -> {
      try {
        if (web == null) crear();
        caja.setVisibility(View.VISIBLE); web.onResume(); acomodar();
        if (web.getUrl() == null || call.getBoolean("ir", false)) web.loadUrl(url);
        call.resolve();
      } catch (Exception e) { call.reject(String.valueOf(e.getMessage())); }
    });
  }

  @PluginMethod
  public void mover(final PluginCall call) { leerCaja(call); getActivity().runOnUiThread(() -> { acomodar(); call.resolve(); }); }

  @PluginMethod
  public void ir(final PluginCall call) {
    final String url = call.getString("url", "");
    getActivity().runOnUiThread(() -> { cerrarHija(); if (web != null && url.startsWith("https://")) web.loadUrl(url); call.resolve(); });
  }

  @PluginMethod
  public void atras(final PluginCall call) {
    getActivity().runOnUiThread(() -> { if (hija != null) { if (hija.canGoBack()) hija.goBack(); else cerrarHija(); } else if (web != null && web.canGoBack()) web.goBack(); call.resolve(); });
  }

  // Se esconde sin perder la búsqueda ni la sesión
  @PluginMethod
  public void cerrar(final PluginCall call) {
    getActivity().runOnUiThread(() -> { cerrarHija(); if (caja != null) { caja.setVisibility(View.GONE); web.onPause(); } CookieManager.getInstance().flush(); getBridge().getWebView().requestFocus(); call.resolve(); });
  }

  // Cierra la sesión de Pinterest en esta tablet
  @PluginMethod
  public void salir(final PluginCall call) {
    getActivity().runOnUiThread(() -> { CookieManager.getInstance().removeAllCookies(ok -> { CookieManager.getInstance().flush(); if (web != null) { web.clearHistory(); web.loadUrl("https://www.pinterest.com/"); } call.resolve(); }); });
  }

  private void leerCaja(PluginCall c) {
    float d = getContext().getResources().getDisplayMetrics().density;
    rx = Math.round(c.getFloat("x", 0f) * d); ry = Math.round(c.getFloat("y", 0f) * d);
    rw = Math.round(c.getFloat("w", 0f) * d); rh = Math.round(c.getFloat("h", 0f) * d);
  }

  private void crear() {
    ViewGroup padre = (ViewGroup) getBridge().getWebView().getParent();
    caja = new FrameLayout(getActivity()); caja.setBackgroundColor(Color.WHITE);
    web = nueva(); caja.addView(web, new FrameLayout.LayoutParams(-1, -1));
    padre.addView(caja, new ViewGroup.LayoutParams(Math.max(1, rw), Math.max(1, rh)));
    // con la app a pantalla completa el teclado taparía el formulario de entrada: la ventana se encoge
    ViewCompat.setOnApplyWindowInsetsListener(caja, (v, i) -> { teclado = i.isVisible(WindowInsetsCompat.Type.ime()) ? i.getInsets(WindowInsetsCompat.Type.ime()).bottom : 0; v.post(this::acomodar); return i; });
    ViewCompat.requestApplyInsets(caja);
  }

  private void acomodar() {
    if (caja == null) return;
    int alto = rh; View p = (View) caja.getParent();
    if (teclado > 0 && p != null && p.getHeight() > 0) alto = Math.max(rh / 4, Math.min(rh, p.getHeight() - teclado - ry));
    ViewGroup.LayoutParams l = caja.getLayoutParams();
    if (l.width != rw || l.height != alto) { l.width = Math.max(1, rw); l.height = Math.max(1, alto); caja.setLayoutParams(l); }
    caja.setTranslationX(rx); caja.setTranslationY(ry); caja.bringToFront();
  }

  @SuppressLint({"SetJavaScriptEnabled", "ClickableViewAccessibility"})
  private WebView nueva() {
    final WebView w = new WebView(getActivity()); WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setSupportMultipleWindows(true); s.setJavaScriptCanOpenWindowsAutomatically(true);
    s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setGeolocationEnabled(false); s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
    s.setBuiltInZoomControls(true); s.setDisplayZoomControls(false); s.setMediaPlaybackRequiresUserGesture(true);
    CookieManager.getInstance().setAcceptCookie(true); CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
    w.addJavascriptInterface(new Puente(), "MuboPuente");
    w.setOnTouchListener((v, e) -> { if (e.getAction() == MotionEvent.ACTION_DOWN || e.getAction() == MotionEvent.ACTION_UP) toque = System.currentTimeMillis(); return false; });
    // mantener presionada cualquier foto también la agrega
    w.setOnLongClickListener(v -> {
      WebView.HitTestResult h = w.getHitTestResult(); int t = h.getType();
      if ((t == WebView.HitTestResult.IMAGE_TYPE || t == WebView.HitTestResult.SRC_IMAGE_ANCHOR_TYPE) && h.getExtra() != null) { bajar(h.getExtra()); return true; }
      return false;
    });
    w.setWebViewClient(new WebViewClient() {
      // enlaces de "abrir en la app" (pinterest://, intent://, market://): nunca sacan a la persona de MUBO
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !"https".equals(r.getUrl().getScheme()); }
      @Override public void onPageStarted(WebView v, String u, Bitmap b) { estado("carga", u); }
      @Override public void onPageFinished(WebView v, String u) { if (dePinterest(u)) v.evaluateJavascript(guion, null); CookieManager.getInstance().flush(); estado("lista", u); }
      @Override public void doUpdateVisitedHistory(WebView v, String u, boolean r) { estado("", u); }
      @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) { if (r.isForMainFrame()) estado("error", r.getUrl().toString()); }
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) { soltar(); estado("cerrada", ""); return true; }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onCreateWindow(WebView v, boolean dialogo, boolean gesto, Message m) {
        if (!gesto) return false;
        cerrarHija(); hija = nueva(); caja.addView(hija, new FrameLayout.LayoutParams(-1, -1));
        ((WebView.WebViewTransport) m.obj).setWebView(hija); m.sendToTarget(); return true;
      }
      @Override public void onCloseWindow(WebView v) { if (v == hija) cerrarHija(); }
    });
    return w;
  }

  private void cerrarHija() { if (hija == null) return; WebView h = hija; hija = null; caja.removeView(h); h.destroy(); }
  private void soltar() { cerrarHija(); if (caja != null) { if (caja.getParent() != null) ((ViewGroup) caja.getParent()).removeView(caja); caja.removeAllViews(); } if (web != null) web.destroy(); web = null; caja = null; }
  private static boolean dePinterest(String u) { try { String h = Uri.parse(u).getHost(); return h != null && h.matches("(.+\\.)?pinterest\\.[a-z.]{2,6}"); } catch (Exception e) { return false; } }
  private void estado(String q, String u) { JSObject r = new JSObject(); r.put("que", q); r.put("url", u); r.put("atras", hija != null || (web != null && web.canGoBack())); notifyListeners("estado", r); }

  private class Puente {
    // Solo fotos de Pinterest y solo si la persona acaba de tocar la ventana
    @JavascriptInterface public void agregar(String u) { if (System.currentTimeMillis() - toque < 2500 && u != null && u.startsWith("https://i.pinimg.com/")) bajar(u); }
  }

  /* Baja la foto en su mejor tamaño y la entrega al tablero */
  private void bajar(final String u) {
    if (bajando.get() > 5) return;
    bajando.incrementAndGet(); avisa("bajando", null, null);
    new Thread(() -> {
      try {
        if (u.startsWith("data:image/")) { int k = u.indexOf(","); avisa("foto", u.substring(k + 1), u.substring(5, u.indexOf(";"))); return; }
        List<String> l = new ArrayList<>();
        if (u.startsWith("https://i.pinimg.com/")) { String r = u.replaceFirst("^https://i\\.pinimg\\.com/[^/]+/", ""); l.add("https://i.pinimg.com/originals/" + r); l.add("https://i.pinimg.com/736x/" + r); }
        l.add(u); Exception x = null;
        for (String q : l) try { String[] f = foto(q); avisa("foto", f[0], f[1]); return; } catch (Exception e) { x = e; }
        throw x;
      } catch (Exception e) { avisa("fallo", null, null); } finally { bajando.decrementAndGet(); }
    }).start();
  }
  private void avisa(String q, String d, String m) { JSObject r = new JSObject(); r.put("que", q); if (d != null) { r.put("data", d); r.put("mime", m); } notifyListeners("foto", r); }

  private String[] foto(String u) throws Exception {
    if (!u.startsWith("https://")) throw new Exception("dirección");
    HttpURLConnection c = (HttpURLConnection) new URL(u).openConnection(); c.setConnectTimeout(12000); c.setReadTimeout(25000); c.setRequestProperty("Accept", "image/*");
    try {
      if (c.getResponseCode() != 200) throw new Exception("HTTP " + c.getResponseCode());
      String m = String.valueOf(c.getContentType()).split(";")[0].trim(); if (!m.startsWith("image/")) throw new Exception("no es foto");
      int max = 12 * 1024 * 1024; if (c.getContentLength() > max) throw new Exception("muy grande");
      ByteArrayOutputStream o = new ByteArrayOutputStream(); InputStream in = c.getInputStream(); byte[] b = new byte[32768]; int n;
      while ((n = in.read(b)) > 0) { o.write(b, 0, n); if (o.size() > max) throw new Exception("muy grande"); }
      return new String[]{Base64.encodeToString(o.toByteArray(), Base64.NO_WRAP), m};
    } finally { c.disconnect(); }
  }

  @Override protected void handleOnPause() { if (web != null) { CookieManager.getInstance().flush(); } }
  @Override protected void handleOnDestroy() { soltar(); }
}
