async def abomination_workshop(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(hand_pos)
    if self.action_object.misc_counter >= len(primary_player.cards):
        if self.action_object.chosen_first_card:
            self.action_object.player_with_action = primary_player.name_player
            self.action_cleanup()
        self.action_object.chosen_first_card = True
        self.action_object.player_with_action = secondary_player.name_player
        self.action_object.misc_counter = secondary_player.get_highest_cost_units()
        if self.action_object.misc_counter >= len(secondary_player.cards):
            self.action_object.player_with_action = primary_player.name_player
            self.action_cleanup()
