.class Lcom/arquizo/protop/MuboPin$Puente;
.super Ljava/lang/Object;
.source "MuboPin.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = Lcom/arquizo/protop/MuboPin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x2
    name = "Puente"
.end annotation


# instance fields
.field final synthetic this$0:Lcom/arquizo/protop/MuboPin;


# direct methods
.method private constructor <init>(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin$Puente;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 155
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method synthetic constructor <init>(Lcom/arquizo/protop/MuboPin;Lcom/arquizo/protop/MuboPin$Puente-IA;)V
    .locals 0

    invoke-direct {p0, p1}, Lcom/arquizo/protop/MuboPin$Puente;-><init>(Lcom/arquizo/protop/MuboPin;)V

    return-void
.end method


# virtual methods
.method public agregar(Ljava/lang/String;)V
    .locals 5
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation

    .line 157
    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v0

    iget-object v2, p0, Lcom/arquizo/protop/MuboPin$Puente;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {v2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgettoque(Lcom/arquizo/protop/MuboPin;)J

    move-result-wide v2

    sub-long/2addr v0, v2

    const-wide/16 v2, 0x9c4

    cmp-long v4, v0, v2

    if-gez v4, :cond_0

    if-eqz p1, :cond_0

    const-string v0, "https://i.pinimg.com/"

    invoke-virtual {p1, v0}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin$Puente;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {v0, p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mbajar(Lcom/arquizo/protop/MuboPin;Ljava/lang/String;)V

    :cond_0
    return-void
.end method
