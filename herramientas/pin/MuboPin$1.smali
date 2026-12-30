.class Lcom/arquizo/protop/MuboPin$1;
.super Landroid/webkit/WebViewClient;
.source "MuboPin.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/arquizo/protop/MuboPin;->nueva()Landroid/webkit/WebView;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:Lcom/arquizo/protop/MuboPin;


# direct methods
.method constructor <init>(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 130
    invoke-direct {p0}, Landroid/webkit/WebViewClient;-><init>()V

    return-void
.end method


# virtual methods
.method public doUpdateVisitedHistory(Landroid/webkit/WebView;Ljava/lang/String;Z)V
    .locals 0

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    const-string p3, ""

    .line 135
    invoke-static {p1, p3, p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V

    return-void
.end method

.method public onPageFinished(Landroid/webkit/WebView;Ljava/lang/String;)V
    .locals 2

    .line 134
    invoke-static {p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$smdePinterest(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {v0}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgetguion(Lcom/arquizo/protop/MuboPin;)Ljava/lang/String;

    move-result-object v0

    const/4 v1, 0x0

    invoke-virtual {p1, v0, v1}, Landroid/webkit/WebView;->evaluateJavascript(Ljava/lang/String;Landroid/webkit/ValueCallback;)V

    :cond_0
    invoke-static {}, Landroid/webkit/CookieManager;->getInstance()Landroid/webkit/CookieManager;

    move-result-object p1

    invoke-virtual {p1}, Landroid/webkit/CookieManager;->flush()V

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    const-string v0, "lista"

    invoke-static {p1, v0, p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V

    return-void
.end method

.method public onPageStarted(Landroid/webkit/WebView;Ljava/lang/String;Landroid/graphics/Bitmap;)V
    .locals 0

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    const-string p3, "carga"

    .line 133
    invoke-static {p1, p3, p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V

    return-void
.end method

.method public onReceivedError(Landroid/webkit/WebView;Landroid/webkit/WebResourceRequest;Landroid/webkit/WebResourceError;)V
    .locals 0

    .line 136
    invoke-interface {p2}, Landroid/webkit/WebResourceRequest;->isForMainFrame()Z

    move-result p1

    if-eqz p1, :cond_0

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-interface {p2}, Landroid/webkit/WebResourceRequest;->getUrl()Landroid/net/Uri;

    move-result-object p2

    invoke-virtual {p2}, Landroid/net/Uri;->toString()Ljava/lang/String;

    move-result-object p2

    const-string p3, "error"

    invoke-static {p1, p3, p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method public onRenderProcessGone(Landroid/webkit/WebView;Landroid/webkit/RenderProcessGoneDetail;)Z
    .locals 1

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 137
    invoke-static {p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$msoltar(Lcom/arquizo/protop/MuboPin;)V

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$1;->this$0:Lcom/arquizo/protop/MuboPin;

    const-string p2, "cerrada"

    const-string v0, ""

    invoke-static {p1, p2, v0}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mestado(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;Ljava/lang/String;)V

    const/4 p1, 0x1

    return p1
.end method

.method public shouldOverrideUrlLoading(Landroid/webkit/WebView;Landroid/webkit/WebResourceRequest;)Z
    .locals 0

    .line 132
    invoke-interface {p2}, Landroid/webkit/WebResourceRequest;->getUrl()Landroid/net/Uri;

    move-result-object p1

    invoke-virtual {p1}, Landroid/net/Uri;->getScheme()Ljava/lang/String;

    move-result-object p1

    const-string p2, "https"

    invoke-virtual {p2, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p1

    xor-int/lit8 p1, p1, 0x1

    return p1
.end method
