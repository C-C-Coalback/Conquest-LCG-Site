async def merciless_reclamation(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if self.action_object.chosen_first_card and not self.action_object.chosen_second_card:
        if chosen_discard == int(primary_player.number):
            card = self.preloaded_find_card(primary_player.discard[pos_discard])
            if card.get_card_type() == "Army" and card.get_faction() == "Necrons":
                if card.check_for_a_trait("Soldier", primary_player.etekh_trait) or \
                        card.check_for_a_trait("Warrior", primary_player.etekh_trait):
                    if card.get_cost() == self.action_object.misc_counter + 1:
                        self.action_object.chosen_second_card = True
                        primary_player.aiming_reticle_coords_discard = pos_discard
                        self.anrakyr_unit_position = pos_discard
