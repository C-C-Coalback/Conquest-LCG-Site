async def shrieking_exarch_anrakyr_discard(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(hand_pos)
    self.action_object.misc_counter = self.action_object.misc_counter - 1
    if self.action_object.misc_counter < 1:
        self.action_object.action_chosen = "Anrakyr the Traveller"
        await self.send_update_message("Continue with the deployment.")
