async def hyperphase_sword(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        primary_player.discard_card_from_hand(int(game_update_string[2]))
        self.action_object.chosen_first_card = True
