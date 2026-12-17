async def optimized_protocol(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_faction() == "Necrons" and card.get_cost() < 4 and card.get_is_unit():
            num, planet, unit = self.reactions_needing_resolving[0].get_position_unit_triggering()
            if primary_player.add_card_to_planet(card, planet) != -1:
                primary_player.used_optimized_protocol = True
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
