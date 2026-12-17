async def guerrilla_tactics_discard(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(hand_pos)
    self.action_object.misc_counter = self.action_object.misc_counter - 1
    if self.action_object.misc_counter < 1:
        self.action_object.action_chosen = "Guerrilla Tactics Move"
        self.action_object.chosen_first_card = False
        self.action_object.misc_target_unit = (-1, -1)
        self.action_object.player_with_action = secondary_player.name_player
