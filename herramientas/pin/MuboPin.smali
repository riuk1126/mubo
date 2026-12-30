.class public Lcom/arquizo/protop/MuboPin;
.super Lcom/getcapacitor/Plugin;
.source "MuboPin.java"


# annotations
.annotation runtime Lcom/getcapacitor/annotation/CapacitorPlugin;
    name = "MuboPin"
.end annotation

.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        Lcom/arquizo/protop/MuboPin$Puente;
    }
.end annotation


# instance fields
.field private final bajando:Ljava/util/concurrent/atomic/AtomicInteger;

.field private caja:Landroid/widget/FrameLayout;

.field private guion:Ljava/lang/String;

.field private hija:Landroid/webkit/WebView;

.field private rh:I

.field private rw:I

.field private rx:I

.field private ry:I

.field private teclado:I

.field private volatile toque:J

.field private web:Landroid/webkit/WebView;


# direct methods
.method public static synthetic $r8$lambda$8blETrkQIhCiXsDKtJOmzjo7Hm8(Lcom/arquizo/protop/MuboPin;Landroid/view/View;Landroidx/core/view/WindowInsetsCompat;)Landroidx/core/view/WindowInsetsCompat;
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$crear$7(Landroid/view/View;Landroidx/core/view/WindowInsetsCompat;)Landroidx/core/view/WindowInsetsCompat;

    move-result-object p0

    return-object p0
.end method

.method public static synthetic $r8$lambda$IfQymGex8yYicOVQlNflHotMwRA(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->acomodar()V

    return-void
.end method

.method public static synthetic $r8$lambda$Ln7d9xS4K_2zNpGmps6DwoCjm2w(Lcom/arquizo/protop/MuboPin;Landroid/view/View;Landroid/view/MotionEvent;)Z
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$nueva$8(Landroid/view/View;Landroid/view/MotionEvent;)Z

    move-result p0

    return p0
.end method

.method public static synthetic $r8$lambda$NO9nCgj2L4uOmyDbzJain3eaSTg(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->lambda$bajar$10(Ljava/lang/String;)V

    return-void
.end method

.method public static synthetic $r8$lambda$RKzxHNpVC1utncYDywwJGl_vbyU(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->lambda$mover$1(Lcom/getcapacitor/PluginCall;)V

    return-void
.end method

.method public static synthetic $r8$lambda$WgXEoc6dbE9kfNqFJyd4n2F8auY(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->lambda$atras$3(Lcom/getcapacitor/PluginCall;)V

    return-void
.end method

.method public static synthetic $r8$lambda$ZWPF8v4cLMoEfQYIwUI9IqTYg4A(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$abrir$0(Lcom/getcapacitor/PluginCall;Ljava/lang/String;)V

    return-void
.end method

.method public static synthetic $r8$lambda$kHN-5tj5oC8x-oJBY0CHW-haLwA(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$ir$2(Ljava/lang/String;Lcom/getcapacitor/PluginCall;)V

    return-void
.end method

.method public static synthetic $r8$lambda$tdq3ISCO3cEl80inbsW22scsOlg(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;Landroid/view/View;)Z
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$nueva$9(Landroid/webkit/WebView;Landroid/view/View;)Z

    move-result p0

    return p0
.end method

.method public static synthetic $r8$lambda$v7Aa9_p7Ujda8jn-V_Ue7-OceIQ(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->lambda$salir$6(Lcom/getcapacitor/PluginCall;)V

    return-void
.end method

.method public static synthetic $r8$lambda$vKE_5Ppafs0w_NB_4JgUc87mi1k(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;Ljava/lang/Boolean;)V
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->lambda$salir$5(Lcom/getcapacitor/PluginCall;Ljava/lang/Boolean;)V

    return-void
.end method

.method public static synthetic $r8$lambda$y3ukEBjxbRlhaQj7ADg4WrHESxw(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->lambda$cerrar$4(Lcom/getcapacitor/PluginCall;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$fgetcaja(Lcom/arquizo/protop/MuboPin;)Landroid/widget/FrameLayout;
    .locals 0

    iget-object p0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetguion(Lcom/arquizo/protop/MuboPin;)Ljava/lang/String;
    .locals 0

    iget-object p0, p0, Lcom/arquizo/protop/MuboPin;->guion:Ljava/lang/String;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgethija(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;
    .locals 0

    iget-object p0, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgettoque(Lcom/arquizo/protop/MuboPin;)J
    .locals 2

    iget-wide v0, p0, Lcom/arquizo/protop/MuboPin;->toque:J

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$fputhija(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;)V
    .locals 0

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    return-void
.end method

.method static bridge synthetic -$$Nest$mbajar(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->bajar(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$mcerrarHija(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->cerrarHija()V

    return-void
.end method

.method static bridge synthetic -$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0, p1, p2}, Lcom/arquizo/protop/MuboPin;->estado(Ljava/lang/String;Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$mnueva(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;
    .locals 0

    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->nueva()Landroid/webkit/WebView;

    move-result-object p0

    return-object p0
.end method

.method static bridge synthetic -$$Nest$msoltar(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->soltar()V

    return-void
.end method

.method static bridge synthetic -$$Nest$smdePinterest(Ljava/lang/String;)Z
    .locals 0

    invoke-static {p0}, Lcom/arquizo/protop/MuboPin;->dePinterest(Ljava/lang/String;)Z

    move-result p0

    return p0
.end method

.method public constructor <init>()V
    .locals 1

    .line 41
    invoke-direct {p0}, Lcom/getcapacitor/Plugin;-><init>()V

    .line 46
    new-instance v0, Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-direct {v0}, Ljava/util/concurrent/atomic/AtomicInteger;-><init>()V

    iput-object v0, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    const-string v0, ""

    iput-object v0, p0, Lcom/arquizo/protop/MuboPin;->guion:Ljava/lang/String;

    return-void
.end method

.method private acomodar()V
    .locals 4

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    if-nez v0, :cond_0

    return-void

    :cond_0
    iget v1, p0, Lcom/arquizo/protop/MuboPin;->rh:I

    .line 108
    invoke-virtual {v0}, Landroid/widget/FrameLayout;->getParent()Landroid/view/ViewParent;

    move-result-object v0

    check-cast v0, Landroid/view/View;

    iget v2, p0, Lcom/arquizo/protop/MuboPin;->teclado:I

    if-lez v2, :cond_1

    if-eqz v0, :cond_1

    .line 109
    invoke-virtual {v0}, Landroid/view/View;->getHeight()I

    move-result v2

    if-lez v2, :cond_1

    iget v1, p0, Lcom/arquizo/protop/MuboPin;->rh:I

    div-int/lit8 v2, v1, 0x4

    invoke-virtual {v0}, Landroid/view/View;->getHeight()I

    move-result v0

    iget v3, p0, Lcom/arquizo/protop/MuboPin;->teclado:I

    sub-int/2addr v0, v3

    iget v3, p0, Lcom/arquizo/protop/MuboPin;->ry:I

    sub-int/2addr v0, v3

    invoke-static {v1, v0}, Ljava/lang/Math;->min(II)I

    move-result v0

    invoke-static {v2, v0}, Ljava/lang/Math;->max(II)I

    move-result v1

    :cond_1
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    .line 110
    invoke-virtual {v0}, Landroid/widget/FrameLayout;->getLayoutParams()Landroid/view/ViewGroup$LayoutParams;

    move-result-object v0

    .line 111
    iget v2, v0, Landroid/view/ViewGroup$LayoutParams;->width:I

    iget v3, p0, Lcom/arquizo/protop/MuboPin;->rw:I

    if-ne v2, v3, :cond_2

    iget v2, v0, Landroid/view/ViewGroup$LayoutParams;->height:I

    if-eq v2, v1, :cond_3

    :cond_2
    iget v2, p0, Lcom/arquizo/protop/MuboPin;->rw:I

    const/4 v3, 0x1

    invoke-static {v3, v2}, Ljava/lang/Math;->max(II)I

    move-result v2

    iput v2, v0, Landroid/view/ViewGroup$LayoutParams;->width:I

    invoke-static {v3, v1}, Ljava/lang/Math;->max(II)I

    move-result v1

    iput v1, v0, Landroid/view/ViewGroup$LayoutParams;->height:I

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    invoke-virtual {v1, v0}, Landroid/widget/FrameLayout;->setLayoutParams(Landroid/view/ViewGroup$LayoutParams;)V

    :cond_3
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    iget v1, p0, Lcom/arquizo/protop/MuboPin;->rx:I

    int-to-float v1, v1

    .line 112
    invoke-virtual {v0, v1}, Landroid/widget/FrameLayout;->setTranslationX(F)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    iget v1, p0, Lcom/arquizo/protop/MuboPin;->ry:I

    int-to-float v1, v1

    invoke-virtual {v0, v1}, Landroid/widget/FrameLayout;->setTranslationY(F)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    invoke-virtual {v0}, Landroid/widget/FrameLayout;->bringToFront()V

    return-void
.end method

.method private avisa(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    .locals 2

    .line 175
    new-instance v0, Lcom/getcapacitor/JSObject;

    invoke-direct {v0}, Lcom/getcapacitor/JSObject;-><init>()V

    const-string v1, "que"

    invoke-virtual {v0, v1, p1}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Ljava/lang/String;)Lcom/getcapacitor/JSObject;

    if-eqz p2, :cond_0

    const-string p1, "data"

    invoke-virtual {v0, p1, p2}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Ljava/lang/String;)Lcom/getcapacitor/JSObject;

    const-string p1, "mime"

    invoke-virtual {v0, p1, p3}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Ljava/lang/String;)Lcom/getcapacitor/JSObject;

    :cond_0
    const-string p1, "foto"

    invoke-virtual {p0, p1, v0}, Lcom/arquizo/protop/MuboPin;->notifyListeners(Ljava/lang/String;Lcom/getcapacitor/JSObject;)V

    return-void
.end method

.method private bajar(Ljava/lang/String;)V
    .locals 2

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    .line 162
    invoke-virtual {v0}, Ljava/util/concurrent/atomic/AtomicInteger;->get()I

    move-result v0

    const/4 v1, 0x5

    if-le v0, v1, :cond_0

    return-void

    :cond_0
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    .line 163
    invoke-virtual {v0}, Ljava/util/concurrent/atomic/AtomicInteger;->incrementAndGet()I

    const-string v0, "bajando"

    const/4 v1, 0x0

    invoke-direct {p0, v0, v1, v1}, Lcom/arquizo/protop/MuboPin;->avisa(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V

    .line 164
    new-instance v0, Ljava/lang/Thread;

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda1;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda1;-><init>(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;)V

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    .line 173
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    return-void
.end method

.method private cerrarHija()V
    .locals 2

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    if-nez v0, :cond_0

    return-void

    :cond_0
    const/4 v1, 0x0

    iput-object v1, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    .line 150
    invoke-virtual {v1, v0}, Landroid/widget/FrameLayout;->removeView(Landroid/view/View;)V

    invoke-virtual {v0}, Landroid/webkit/WebView;->destroy()V

    return-void
.end method

.method private crear()V
    .locals 6

    .line 97
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getBridge()Lcom/getcapacitor/Bridge;

    move-result-object v0

    invoke-virtual {v0}, Lcom/getcapacitor/Bridge;->getWebView()Landroid/webkit/WebView;

    move-result-object v0

    invoke-virtual {v0}, Landroid/webkit/WebView;->getParent()Landroid/view/ViewParent;

    move-result-object v0

    check-cast v0, Landroid/view/ViewGroup;

    .line 98
    new-instance v1, Landroid/widget/FrameLayout;

    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v2

    invoke-direct {v1, v2}, Landroid/widget/FrameLayout;-><init>(Landroid/content/Context;)V

    iput-object v1, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    const/4 v2, -0x1

    invoke-virtual {v1, v2}, Landroid/widget/FrameLayout;->setBackgroundColor(I)V

    .line 99
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->nueva()Landroid/webkit/WebView;

    move-result-object v1

    iput-object v1, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    iget-object v3, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    new-instance v4, Landroid/widget/FrameLayout$LayoutParams;

    invoke-direct {v4, v2, v2}, Landroid/widget/FrameLayout$LayoutParams;-><init>(II)V

    invoke-virtual {v3, v1, v4}, Landroid/widget/FrameLayout;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    .line 100
    new-instance v2, Landroid/view/ViewGroup$LayoutParams;

    iget v3, p0, Lcom/arquizo/protop/MuboPin;->rw:I

    const/4 v4, 0x1

    invoke-static {v4, v3}, Ljava/lang/Math;->max(II)I

    move-result v3

    iget v5, p0, Lcom/arquizo/protop/MuboPin;->rh:I

    invoke-static {v4, v5}, Ljava/lang/Math;->max(II)I

    move-result v4

    invoke-direct {v2, v3, v4}, Landroid/view/ViewGroup$LayoutParams;-><init>(II)V

    invoke-virtual {v0, v1, v2}, Landroid/view/ViewGroup;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    .line 102
    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda8;

    invoke-direct {v1, p0}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda8;-><init>(Lcom/arquizo/protop/MuboPin;)V

    invoke-static {v0, v1}, Landroidx/core/view/ViewCompat;->setOnApplyWindowInsetsListener(Landroid/view/View;Landroidx/core/view/OnApplyWindowInsetsListener;)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    .line 103
    invoke-static {v0}, Landroidx/core/view/ViewCompat;->requestApplyInsets(Landroid/view/View;)V

    return-void
.end method

.method private static dePinterest(Ljava/lang/String;)Z
    .locals 2

    const/4 v0, 0x0

    .line 152
    :try_start_0
    invoke-static {p0}, Landroid/net/Uri;->parse(Ljava/lang/String;)Landroid/net/Uri;

    move-result-object p0

    invoke-virtual {p0}, Landroid/net/Uri;->getHost()Ljava/lang/String;

    move-result-object p0

    if-eqz p0, :cond_0

    const-string v1, "(.+\\.)?pinterest\\.[a-z.]{2,6}"

    invoke-virtual {p0, v1}, Ljava/lang/String;->matches(Ljava/lang/String;)Z

    move-result p0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    if-eqz p0, :cond_0

    const/4 v0, 0x1

    :catch_0
    :cond_0
    return v0
.end method

.method private estado(Ljava/lang/String;Ljava/lang/String;)V
    .locals 2

    .line 153
    new-instance v0, Lcom/getcapacitor/JSObject;

    invoke-direct {v0}, Lcom/getcapacitor/JSObject;-><init>()V

    const-string v1, "que"

    invoke-virtual {v0, v1, p1}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Ljava/lang/String;)Lcom/getcapacitor/JSObject;

    const-string p1, "url"

    invoke-virtual {v0, p1, p2}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Ljava/lang/String;)Lcom/getcapacitor/JSObject;

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    if-nez p1, :cond_1

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz p1, :cond_0

    invoke-virtual {p1}, Landroid/webkit/WebView;->canGoBack()Z

    move-result p1

    if-eqz p1, :cond_0

    goto :goto_0

    :cond_0
    const/4 p1, 0x0

    goto :goto_1

    :cond_1
    :goto_0
    const/4 p1, 0x1

    :goto_1
    const-string p2, "atras"

    invoke-virtual {v0, p2, p1}, Lcom/getcapacitor/JSObject;->put(Ljava/lang/String;Z)Lcom/getcapacitor/JSObject;

    const-string p1, "estado"

    invoke-virtual {p0, p1, v0}, Lcom/arquizo/protop/MuboPin;->notifyListeners(Ljava/lang/String;Lcom/getcapacitor/JSObject;)V

    return-void
.end method

.method private foto(Ljava/lang/String;)[Ljava/lang/String;
    .locals 8
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const-string v0, "HTTP "

    const-string v1, "https://"

    .line 178
    invoke-virtual {p1, v1}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_5

    .line 179
    new-instance v1, Ljava/net/URL;

    invoke-direct {v1, p1}, Ljava/net/URL;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/net/URL;->openConnection()Ljava/net/URLConnection;

    move-result-object p1

    check-cast p1, Ljava/net/HttpURLConnection;

    const/16 v1, 0x2ee0

    invoke-virtual {p1, v1}, Ljava/net/HttpURLConnection;->setConnectTimeout(I)V

    const/16 v1, 0x61a8

    invoke-virtual {p1, v1}, Ljava/net/HttpURLConnection;->setReadTimeout(I)V

    const-string v1, "Accept"

    const-string v2, "image/*"

    invoke-virtual {p1, v1, v2}, Ljava/net/HttpURLConnection;->setRequestProperty(Ljava/lang/String;Ljava/lang/String;)V

    .line 181
    :try_start_0
    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->getResponseCode()I

    move-result v1

    const/16 v2, 0xc8

    if-ne v1, v2, :cond_4

    .line 182
    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->getContentType()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, ";"

    invoke-virtual {v0, v1}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v0

    const/4 v1, 0x0

    aget-object v0, v0, v1

    invoke-virtual {v0}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v0

    const-string v2, "image/"

    invoke-virtual {v0, v2}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_3

    .line 183
    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->getContentLength()I

    move-result v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const-string v3, "muy grande"

    const/high16 v4, 0xc00000

    if-gt v2, v4, :cond_2

    .line 184
    :try_start_1
    new-instance v2, Ljava/io/ByteArrayOutputStream;

    invoke-direct {v2}, Ljava/io/ByteArrayOutputStream;-><init>()V

    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->getInputStream()Ljava/io/InputStream;

    move-result-object v5

    const v6, 0x8000

    new-array v6, v6, [B

    .line 185
    :goto_0
    invoke-virtual {v5, v6}, Ljava/io/InputStream;->read([B)I

    move-result v7

    if-lez v7, :cond_1

    invoke-virtual {v2, v6, v1, v7}, Ljava/io/ByteArrayOutputStream;->write([BII)V

    invoke-virtual {v2}, Ljava/io/ByteArrayOutputStream;->size()I

    move-result v7

    if-gt v7, v4, :cond_0

    goto :goto_0

    :cond_0
    new-instance v0, Ljava/lang/Exception;

    invoke-direct {v0, v3}, Ljava/lang/Exception;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_1
    const/4 v3, 0x2

    new-array v4, v3, [Ljava/lang/String;

    .line 186
    invoke-virtual {v2}, Ljava/io/ByteArrayOutputStream;->toByteArray()[B

    move-result-object v2

    invoke-static {v2, v3}, Landroid/util/Base64;->encodeToString([BI)Ljava/lang/String;

    move-result-object v2

    aput-object v2, v4, v1

    const/4 v1, 0x1

    aput-object v0, v4, v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    .line 187
    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->disconnect()V

    return-object v4

    .line 183
    :cond_2
    :try_start_2
    new-instance v0, Ljava/lang/Exception;

    invoke-direct {v0, v3}, Ljava/lang/Exception;-><init>(Ljava/lang/String;)V

    throw v0

    .line 182
    :cond_3
    new-instance v0, Ljava/lang/Exception;

    const-string v1, "no es foto"

    invoke-direct {v0, v1}, Ljava/lang/Exception;-><init>(Ljava/lang/String;)V

    throw v0

    .line 181
    :cond_4
    new-instance v1, Ljava/lang/Exception;

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->getResponseCode()I

    move-result v0

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, Ljava/lang/Exception;-><init>(Ljava/lang/String;)V

    throw v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    :catchall_0
    move-exception v0

    .line 187
    invoke-virtual {p1}, Ljava/net/HttpURLConnection;->disconnect()V

    throw v0

    .line 178
    :cond_5
    new-instance p1, Ljava/lang/Exception;

    const-string v0, "direcci\u00f3n"

    invoke-direct {p1, v0}, Ljava/lang/Exception;-><init>(Ljava/lang/String;)V

    throw p1
.end method

.method private synthetic lambda$abrir$0(Lcom/getcapacitor/PluginCall;Ljava/lang/String;)V
    .locals 2

    :try_start_0
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-nez v0, :cond_0

    .line 56
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->crear()V

    :cond_0
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    const/4 v1, 0x0

    .line 57
    invoke-virtual {v0, v1}, Landroid/widget/FrameLayout;->setVisibility(I)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    invoke-virtual {v0}, Landroid/webkit/WebView;->onResume()V

    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->acomodar()V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    .line 58
    invoke-virtual {v0}, Landroid/webkit/WebView;->getUrl()Ljava/lang/String;

    move-result-object v0

    if-eqz v0, :cond_1

    const-string v0, "ir"

    invoke-static {v1}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v1

    invoke-virtual {p1, v0, v1}, Lcom/getcapacitor/PluginCall;->getBoolean(Ljava/lang/String;Ljava/lang/Boolean;)Ljava/lang/Boolean;

    move-result-object v0

    invoke-virtual {v0}, Ljava/lang/Boolean;->booleanValue()Z

    move-result v0

    if-eqz v0, :cond_2

    :cond_1
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    invoke-virtual {v0, p2}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V

    .line 59
    :cond_2
    invoke-virtual {p1}, Lcom/getcapacitor/PluginCall;->resolve()V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    :catch_0
    move-exception p2

    .line 60
    invoke-virtual {p2}, Ljava/lang/Exception;->getMessage()Ljava/lang/String;

    move-result-object p2

    invoke-static {p2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p2

    invoke-virtual {p1, p2}, Lcom/getcapacitor/PluginCall;->reject(Ljava/lang/String;)V

    :goto_0
    return-void
.end method

.method private synthetic lambda$atras$3(Lcom/getcapacitor/PluginCall;)V
    .locals 1

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    if-eqz v0, :cond_1

    .line 75
    invoke-virtual {v0}, Landroid/webkit/WebView;->canGoBack()Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->hija:Landroid/webkit/WebView;

    :goto_0
    invoke-virtual {v0}, Landroid/webkit/WebView;->goBack()V

    goto :goto_1

    :cond_0
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->cerrarHija()V

    goto :goto_1

    :cond_1
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz v0, :cond_2

    invoke-virtual {v0}, Landroid/webkit/WebView;->canGoBack()Z

    move-result v0

    if-eqz v0, :cond_2

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    goto :goto_0

    :cond_2
    :goto_1
    invoke-virtual {p1}, Lcom/getcapacitor/PluginCall;->resolve()V

    return-void
.end method

.method private synthetic lambda$bajar$10(Ljava/lang/String;)V
    .locals 8

    const-string v0, "https://i.pinimg.com/736x/"

    const-string v1, "https://i.pinimg.com/originals/"

    const/4 v2, 0x0

    :try_start_0
    const-string v3, "data:image/"

    .line 166
    invoke-virtual {p1, v3}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v3
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_1
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/4 v4, 0x1

    const-string v5, "foto"

    if-eqz v3, :cond_0

    :try_start_1
    const-string v0, ","

    invoke-virtual {p1, v0}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v0

    add-int/2addr v0, v4

    invoke-virtual {p1, v0}, Ljava/lang/String;->substring(I)Ljava/lang/String;

    move-result-object v0

    const-string v1, ";"

    invoke-virtual {p1, v1}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v1

    const/4 v3, 0x5

    invoke-virtual {p1, v3, v1}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, v5, v0, p1}, Lcom/arquizo/protop/MuboPin;->avisa(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    :try_end_1
    .catch Ljava/lang/Exception; {:try_start_1 .. :try_end_1} :catch_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :goto_0
    iget-object p1, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    .line 172
    invoke-virtual {p1}, Ljava/util/concurrent/atomic/AtomicInteger;->decrementAndGet()I

    return-void

    .line 167
    :cond_0
    :try_start_2
    new-instance v3, Ljava/util/ArrayList;

    invoke-direct {v3}, Ljava/util/ArrayList;-><init>()V

    const-string v6, "https://i.pinimg.com/"

    .line 168
    invoke-virtual {p1, v6}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v6

    if-eqz v6, :cond_1

    const-string v6, "^https://i\\.pinimg\\.com/[^/]+/"

    const-string v7, ""

    invoke-virtual {p1, v6, v7}, Ljava/lang/String;->replaceFirst(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v6

    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-interface {v3, v1}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-interface {v3, v0}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    .line 169
    :cond_1
    invoke-interface {v3, p1}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    .line 170
    invoke-interface {v3}, Ljava/util/List;->iterator()Ljava/util/Iterator;

    move-result-object p1

    move-object v0, v2

    :goto_1
    invoke-interface {p1}, Ljava/util/Iterator;->hasNext()Z

    move-result v1

    if-eqz v1, :cond_2

    invoke-interface {p1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Ljava/lang/String;
    :try_end_2
    .catch Ljava/lang/Exception; {:try_start_2 .. :try_end_2} :catch_1
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    :try_start_3
    invoke-direct {p0, v0}, Lcom/arquizo/protop/MuboPin;->foto(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v0

    const/4 v1, 0x0

    aget-object v1, v0, v1

    aget-object v0, v0, v4

    invoke-direct {p0, v5, v1, v0}, Lcom/arquizo/protop/MuboPin;->avisa(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    :try_end_3
    .catch Ljava/lang/Exception; {:try_start_3 .. :try_end_3} :catch_0
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    goto :goto_0

    :catch_0
    move-exception v0

    goto :goto_1

    .line 171
    :cond_2
    :try_start_4
    throw v0
    :try_end_4
    .catch Ljava/lang/Exception; {:try_start_4 .. :try_end_4} :catch_1
    .catchall {:try_start_4 .. :try_end_4} :catchall_0

    :catchall_0
    move-exception p1

    goto :goto_2

    :catch_1
    :try_start_5
    const-string p1, "fallo"

    .line 172
    invoke-direct {p0, p1, v2, v2}, Lcom/arquizo/protop/MuboPin;->avisa(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_0

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-virtual {p1}, Ljava/util/concurrent/atomic/AtomicInteger;->decrementAndGet()I

    return-void

    :goto_2
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->bajando:Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-virtual {v0}, Ljava/util/concurrent/atomic/AtomicInteger;->decrementAndGet()I

    throw p1
.end method

.method private synthetic lambda$cerrar$4(Lcom/getcapacitor/PluginCall;)V
    .locals 2

    .line 81
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->cerrarHija()V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    if-eqz v0, :cond_0

    const/16 v1, 0x8

    invoke-virtual {v0, v1}, Landroid/widget/FrameLayout;->setVisibility(I)V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    invoke-virtual {v0}, Landroid/webkit/WebView;->onPause()V

    :cond_0
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object v0

    invoke-virtual {v0}, Landroid/webkit/CookieManager;->flush()V

    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getBridge()Lcom/getcapacitor/Bridge;

    move-result-object v0

    invoke-virtual {v0}, Lcom/getcapacitor/Bridge;->getWebView()Landroid/webkit/WebView;

    move-result-object v0

    invoke-virtual {v0}, Landroid/webkit/WebView;->requestFocus()Z

    invoke-virtual {p1}, Lcom/getcapacitor/PluginCall;->resolve()V

    return-void
.end method

.method private synthetic lambda$crear$7(Landroid/view/View;Landroidx/core/view/WindowInsetsCompat;)Landroidx/core/view/WindowInsetsCompat;
    .locals 1

    .line 102
    invoke-static {}, Landroidx/core/view/WindowInsetsCompat$Type;->ime()I

    move-result v0

    invoke-virtual {p2, v0}, Landroidx/core/view/WindowInsetsCompat;->isVisible(I)Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {}, Landroidx/core/view/WindowInsetsCompat$Type;->ime()I

    move-result v0

    invoke-virtual {p2, v0}, Landroidx/core/view/WindowInsetsCompat;->getInsets(I)Landroidx/core/graphics/Insets;

    move-result-object v0

    iget v0, v0, Landroidx/core/graphics/Insets;->bottom:I

    goto :goto_0

    :cond_0
    const/4 v0, 0x0

    :goto_0
    iput v0, p0, Lcom/arquizo/protop/MuboPin;->teclado:I

    new-instance v0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda2;

    invoke-direct {v0, p0}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda2;-><init>(Lcom/arquizo/protop/MuboPin;)V

    invoke-virtual {p1, v0}, Landroid/view/View;->post(Ljava/lang/Runnable;)Z

    return-object p2
.end method

.method private synthetic lambda$ir$2(Ljava/lang/String;Lcom/getcapacitor/PluginCall;)V
    .locals 1

    .line 70
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->cerrarHija()V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz v0, :cond_0

    const-string v0, "https://"

    invoke-virtual {p1, v0}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    invoke-virtual {v0, p1}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V

    :cond_0
    invoke-virtual {p2}, Lcom/getcapacitor/PluginCall;->resolve()V

    return-void
.end method

.method private synthetic lambda$mover$1(Lcom/getcapacitor/PluginCall;)V
    .locals 0

    .line 65
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->acomodar()V

    invoke-virtual {p1}, Lcom/getcapacitor/PluginCall;->resolve()V

    return-void
.end method

.method private synthetic lambda$nueva$8(Landroid/view/View;Landroid/view/MotionEvent;)Z
    .locals 0

    .line 123
    invoke-virtual {p2}, Landroid/view/MotionEvent;->getAction()I

    move-result p1

    if-eqz p1, :cond_0

    invoke-virtual {p2}, Landroid/view/MotionEvent;->getAction()I

    move-result p1

    const/4 p2, 0x1

    if-ne p1, p2, :cond_1

    :cond_0
    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide p1

    iput-wide p1, p0, Lcom/arquizo/protop/MuboPin;->toque:J

    :cond_1
    const/4 p1, 0x0

    return p1
.end method

.method private synthetic lambda$nueva$9(Landroid/webkit/WebView;Landroid/view/View;)Z
    .locals 1

    .line 126
    invoke-virtual {p1}, Landroid/webkit/WebView;->getHitTestResult()Landroid/webkit/WebView$HitTestResult;

    move-result-object p1

    invoke-virtual {p1}, Landroid/webkit/WebView$HitTestResult;->getType()I

    move-result p2

    const/4 v0, 0x5

    if-eq p2, v0, :cond_0

    const/16 v0, 0x8

    if-ne p2, v0, :cond_1

    .line 127
    :cond_0
    invoke-virtual {p1}, Landroid/webkit/WebView$HitTestResult;->getExtra()Ljava/lang/String;

    move-result-object p2

    if-eqz p2, :cond_1

    invoke-virtual {p1}, Landroid/webkit/WebView$HitTestResult;->getExtra()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->bajar(Ljava/lang/String;)V

    const/4 p1, 0x1

    return p1

    :cond_1
    const/4 p1, 0x0

    return p1
.end method

.method private synthetic lambda$salir$5(Lcom/getcapacitor/PluginCall;Ljava/lang/Boolean;)V
    .locals 1

    .line 87
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object p2

    invoke-virtual {p2}, Landroid/webkit/CookieManager;->flush()V

    iget-object p2, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz p2, :cond_0

    invoke-virtual {p2}, Landroid/webkit/WebView;->clearHistory()V

    iget-object p2, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    const-string v0, "https://www.pinterest.com/"

    invoke-virtual {p2, v0}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V

    :cond_0
    invoke-virtual {p1}, Lcom/getcapacitor/PluginCall;->resolve()V

    return-void
.end method

.method private synthetic lambda$salir$6(Lcom/getcapacitor/PluginCall;)V
    .locals 2

    .line 87
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object v0

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v0, v1}, Landroid/webkit/CookieManager;->removeAllCookies(Landroid/webkit/ValueCallback;)V

    return-void
.end method

.method private leerCaja(Lcom/getcapacitor/PluginCall;)V
    .locals 3

    .line 91
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getContext()Landroid/content/Context;

    move-result-object v0

    invoke-virtual {v0}, Landroid/content/Context;->getResources()Landroid/content/res/Resources;

    move-result-object v0

    invoke-virtual {v0}, Landroid/content/res/Resources;->getDisplayMetrics()Landroid/util/DisplayMetrics;

    move-result-object v0

    iget v0, v0, Landroid/util/DisplayMetrics;->density:F

    const/4 v1, 0x0

    .line 92
    invoke-static {v1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    const-string v2, "x"

    invoke-virtual {p1, v2, v1}, Lcom/getcapacitor/PluginCall;->getFloat(Ljava/lang/String;Ljava/lang/Float;)Ljava/lang/Float;

    move-result-object v2

    invoke-virtual {v2}, Ljava/lang/Float;->floatValue()F

    move-result v2

    mul-float v2, v2, v0

    invoke-static {v2}, Ljava/lang/Math;->round(F)I

    move-result v2

    iput v2, p0, Lcom/arquizo/protop/MuboPin;->rx:I

    const-string v2, "y"

    invoke-virtual {p1, v2, v1}, Lcom/getcapacitor/PluginCall;->getFloat(Ljava/lang/String;Ljava/lang/Float;)Ljava/lang/Float;

    move-result-object v2

    invoke-virtual {v2}, Ljava/lang/Float;->floatValue()F

    move-result v2

    mul-float v2, v2, v0

    invoke-static {v2}, Ljava/lang/Math;->round(F)I

    move-result v2

    iput v2, p0, Lcom/arquizo/protop/MuboPin;->ry:I

    const-string v2, "w"

    .line 93
    invoke-virtual {p1, v2, v1}, Lcom/getcapacitor/PluginCall;->getFloat(Ljava/lang/String;Ljava/lang/Float;)Ljava/lang/Float;

    move-result-object v2

    invoke-virtual {v2}, Ljava/lang/Float;->floatValue()F

    move-result v2

    mul-float v2, v2, v0

    invoke-static {v2}, Ljava/lang/Math;->round(F)I

    move-result v2

    iput v2, p0, Lcom/arquizo/protop/MuboPin;->rw:I

    const-string v2, "h"

    invoke-virtual {p1, v2, v1}, Lcom/getcapacitor/PluginCall;->getFloat(Ljava/lang/String;Ljava/lang/Float;)Ljava/lang/Float;

    move-result-object p1

    invoke-virtual {p1}, Ljava/lang/Float;->floatValue()F

    move-result p1

    mul-float p1, p1, v0

    invoke-static {p1}, Ljava/lang/Math;->round(F)I

    move-result p1

    iput p1, p0, Lcom/arquizo/protop/MuboPin;->rh:I

    return-void
.end method

.method private nueva()Landroid/webkit/WebView;
    .locals 4

    .line 117
    new-instance v0, Landroid/webkit/WebView;

    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v1

    invoke-direct {v0, v1}, Landroid/webkit/WebView;-><init>(Landroid/content/Context;)V

    invoke-virtual {v0}, Landroid/webkit/WebView;->getSettings()Landroid/webkit/WebSettings;

    move-result-object v1

    const/4 v2, 0x1

    .line 118
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setJavaScriptEnabled(Z)V

    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setDomStorageEnabled(Z)V

    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setSupportMultipleWindows(Z)V

    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setJavaScriptCanOpenWindowsAutomatically(Z)V

    const/4 v3, 0x0

    .line 119
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowFileAccess(Z)V

    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowContentAccess(Z)V

    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setGeolocationEnabled(Z)V

    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setMixedContentMode(I)V

    .line 120
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setBuiltInZoomControls(Z)V

    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setDisplayZoomControls(Z)V

    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setMediaPlaybackRequiresUserGesture(Z)V

    .line 121
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object v1

    invoke-virtual {v1, v2}, Landroid/webkit/CookieManager;->setAcceptCookie(Z)V

    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object v1

    invoke-virtual {v1, v0, v2}, Landroid/webkit/CookieManager;->setAcceptThirdPartyCookies(Landroid/webkit/WebView;Z)V

    .line 122
    new-instance v1, Lcom/arquizo/protop/MuboPin$Puente;

    const/4 v2, 0x0

    invoke-direct {v1, p0, v2}, Lcom/arquizo/protop/MuboPin$Puente;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/arquizo/protop/MuboPin$Puente-IA;)V

    const-string v2, "MuboPuente"

    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V

    .line 123
    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda5;

    invoke-direct {v1, p0}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda5;-><init>(Lcom/arquizo/protop/MuboPin;)V

    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->setOnTouchListener(Landroid/view/View$OnTouchListener;)V

    .line 125
    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;

    invoke-direct {v1, p0, v0}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;-><init>(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;)V

    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->setOnLongClickListener(Landroid/view/View$OnLongClickListener;)V

    .line 130
    new-instance v1, Lcom/arquizo/protop/MuboPin$1;

    invoke-direct {v1, p0}, Lcom/arquizo/protop/MuboPin$1;-><init>(Lcom/arquizo/protop/MuboPin;)V

    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->setWebViewClient(Landroid/webkit/WebViewClient;)V

    .line 139
    new-instance v1, Lcom/arquizo/protop/MuboPin$2;

    invoke-direct {v1, p0}, Lcom/arquizo/protop/MuboPin$2;-><init>(Lcom/arquizo/protop/MuboPin;)V

    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->setWebChromeClient(Landroid/webkit/WebChromeClient;)V

    return-object v0
.end method

.method private soltar()V
    .locals 2

    .line 151
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->cerrarHija()V

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    if-eqz v0, :cond_1

    invoke-virtual {v0}, Landroid/widget/FrameLayout;->getParent()Landroid/view/ViewParent;

    move-result-object v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    invoke-virtual {v0}, Landroid/widget/FrameLayout;->getParent()Landroid/view/ViewParent;

    move-result-object v0

    check-cast v0, Landroid/view/ViewGroup;

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    invoke-virtual {v0, v1}, Landroid/view/ViewGroup;->removeView(Landroid/view/View;)V

    :cond_0
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    invoke-virtual {v0}, Landroid/widget/FrameLayout;->removeAllViews()V

    :cond_1
    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz v0, :cond_2

    invoke-virtual {v0}, Landroid/webkit/WebView;->destroy()V

    :cond_2
    const/4 v0, 0x0

    iput-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    iput-object v0, p0, Lcom/arquizo/protop/MuboPin;->caja:Landroid/widget/FrameLayout;

    return-void
.end method


# virtual methods
.method public abrir(Lcom/getcapacitor/PluginCall;)V
    .locals 3
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    const-string v0, "guion"

    const-string v1, ""

    .line 51
    invoke-virtual {p1, v0, v1}, Lcom/getcapacitor/PluginCall;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    iput-object v0, p0, Lcom/arquizo/protop/MuboPin;->guion:Ljava/lang/String;

    .line 52
    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->leerCaja(Lcom/getcapacitor/PluginCall;)V

    const-string v0, "url"

    const-string v1, "https://www.pinterest.com/"

    .line 53
    invoke-virtual {p1, v0, v1}, Lcom/getcapacitor/PluginCall;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    .line 54
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v1

    new-instance v2, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda9;

    invoke-direct {v2, p0, p1, v0}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda9;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;Ljava/lang/String;)V

    invoke-virtual {v1, v2}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

.method public atras(Lcom/getcapacitor/PluginCall;)V
    .locals 2
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    .line 75
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v0

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda0;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda0;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v0, v1}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

.method public cerrar(Lcom/getcapacitor/PluginCall;)V
    .locals 2
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    .line 81
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v0

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda11;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda11;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v0, v1}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

.method protected handleOnDestroy()V
    .locals 0

    .line 191
    invoke-direct {p0}, Lcom/arquizo/protop/MuboPin;->soltar()V

    return-void
.end method

.method protected handleOnPause()V
    .locals 1

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin;->web:Landroid/webkit/WebView;

    if-eqz v0, :cond_0

    .line 190
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object v0

    invoke-virtual {v0}, Landroid/webkit/CookieManager;->flush()V

    :cond_0
    return-void
.end method

.method public ir(Lcom/getcapacitor/PluginCall;)V
    .locals 3
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    const-string v0, "url"

    const-string v1, ""

    .line 69
    invoke-virtual {p1, v0, v1}, Lcom/getcapacitor/PluginCall;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    .line 70
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v1

    new-instance v2, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda7;

    invoke-direct {v2, p0, v0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda7;-><init>(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v1, v2}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

.method public mover(Lcom/getcapacitor/PluginCall;)V
    .locals 2
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    .line 65
    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin;->leerCaja(Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v0

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda4;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda4;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v0, v1}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method

.method public salir(Lcom/getcapacitor/PluginCall;)V
    .locals 2
    .annotation runtime Lcom/getcapacitor/PluginMethod;
    .end annotation

    .line 87
    invoke-virtual {p0}, Lcom/arquizo/protop/MuboPin;->getActivity()Landroidx/appcompat/app/AppCompatActivity;

    move-result-object v0

    new-instance v1, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda10;

    invoke-direct {v1, p0, p1}, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda10;-><init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V

    invoke-virtual {v0, v1}, Landroidx/appcompat/app/AppCompatActivity;->runOnUiThread(Ljava/lang/Runnable;)V

    return-void
.end method
