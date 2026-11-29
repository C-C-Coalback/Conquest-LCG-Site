async def morkanaut_rekuperator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if og_pla == planet_pos:
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1,
                                                    preventable=False, rickety_warbuggy=True)
            self.queue_special_damage_begins_sound()
            if player_owning_card.check_if_card_is_destroyed(planet_pos, unit_pos):
                primary_player.number_cards_to_search = 6
                if primary_player.number_cards_to_search > len(primary_player.deck):
                    primary_player.number_cards_to_search = len(primary_player.deck)
                if primary_player.number_cards_to_search == 0:
                    self.delete_reaction()
                else:
                    self.choice_context = "Morkanaut Rekuperator Rally"
                    self.name_player_making_choices = primary_player.name_player
                    self.choices_available = primary_player.deck[:primary_player.number_cards_to_search]
                    self.create_choices(
                        self.choices_available,
                        general_imaging_format="All"
                    )
            else:
                self.delete_reaction()
