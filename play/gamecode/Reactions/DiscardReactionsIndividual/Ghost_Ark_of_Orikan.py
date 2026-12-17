async def ghost_ark_of_orikan(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_card_type() == "Army" and card.get_faction() == "Necrons" and \
                (card.check_for_a_trait("Warrior", primary_player.etekh_trait) or
                    card.check_for_a_trait("Soldier", primary_player.etekh_trait)):
            if card.get_cost() < self.ghost_ark_of_orikan:
                num, planet, unit = self.reactions_needing_resolving[0].get_position_unit_triggering()
                if primary_player.add_card_to_planet(card, planet, already_exhausted=True) != -1:
                    position_of_unit = primary_player.count_units_at_planet(planet) - 1
                    primary_player.get_card_given_pos(planet, position_of_unit). \
                        valid_target_dynastic_weaponry = True
                    if "Dynastic Weaponry" in primary_player.discard:
                        if not primary_player.check_if_already_have_reaction("Dynastic Weaponry"):
                            self.create_reaction("Dynastic Weaponry", primary_player.name_player,
                                                    (int(primary_player.get_number()), planet, position_of_unit))
                    if primary_player.optimized_protocol_check():
                        self.create_reaction("Optimized Protocol", primary_player.name_player,
                                                (int(primary_player.get_number()), planet, position_of_unit))
                    primary_player.remove_card_from_discard(pos_discard)
                self.delete_reaction()
