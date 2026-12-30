.class public final synthetic Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Landroid/webkit/ValueCallback;


# instance fields
.field public final synthetic f$0:Lcom/arquizo/protop/MuboPin;

.field public final synthetic f$1:Lcom/getcapacitor/PluginCall;


# direct methods
.method public synthetic constructor <init>(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;->f$0:Lcom/arquizo/protop/MuboPin;

    iput-object p2, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;->f$1:Lcom/getcapacitor/PluginCall;

    return-void
.end method


# virtual methods
.method public final onReceiveValue(Ljava/lang/Object;)V
    .locals 2

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;->f$0:Lcom/arquizo/protop/MuboPin;

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda3;->f$1:Lcom/getcapacitor/PluginCall;

    check-cast p1, Ljava/lang/Boolean;

    invoke-static {v0, v1, p1}, Lcom/arquizo/protop/MuboPin;->$r8$lambda$vKE_5Ppafs0w_NB_4JgUc87mi1k(Lcom/arquizo/protop/MuboPin;Lcom/getcapacitor/PluginCall;Ljava/lang/Boolean;)V

    return-void
.end method
