async def merciless_reclamation(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(int(game_update_string[2]))
        if card is None:
            return None
        if card.get_card_type() == "Army" and card.get_faction() == "Necrons":
            if card.check_for_a_trait("Soldier", primary_player.etekh_trait) or \
                    card.check_for_a_trait("Warrior", primary_player.etekh_trait):
                self.action_object.misc_counter = card.get_cost()
                primary_player.discard_card_from_hand(hand_pos)
                self.action_object.chosen_first_card = True
