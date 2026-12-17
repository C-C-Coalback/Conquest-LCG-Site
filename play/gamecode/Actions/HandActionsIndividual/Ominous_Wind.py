async def ominous_wind(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(int(game_update_string[2]))
    self.action_object.misc_counter = self.action_object.misc_counter - 1
    if self.action_object.misc_counter > 0:
        await self.send_update_message(str(self.action_object.misc_counter) + " cards left to discard")
    else:
        primary_player.resolve_played_any_event()
        self.action_cleanup()
