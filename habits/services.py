from django.conf import settings
import vk_api, random

def send_vk_message(user_id, message):
    if settings.VK_TOKEN:
        session = vk_api.VkApi(token=settings.VK_TOKEN)
        vk = session.get_api()
        vk.messages.send(
            peer=user_id,
            message=message,
            random_id=random.randint(10**9, 10**10),
        )
