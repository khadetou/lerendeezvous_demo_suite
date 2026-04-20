def post_init_hook(env):
    if not env:
        return
    env["lerdv.demo.loader"].sudo().load_full_demo()
