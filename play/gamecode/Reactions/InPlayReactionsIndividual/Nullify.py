async def nullify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        planet_pos = int(game_update_string[2])
        unit_pos = int(game_update_string[3])
        if primary_player.valid_nullify_unit(planet_pos, unit_pos):
            primary_player.exhaust_given_pos(planet_pos, unit_pos)
            if primary_player.urien_relevant:
                primary_player.spend_resources(1)
            primary_player.num_nullify_played += 1
            self.nullify_count += 1
            if secondary_player.nullify_check():
                self.choices_available = ["Yes", "No"]
                self.name_player_making_choices = secondary_player.name_player
                self.choice_context = "Use Nullify?"
                await self.send_update_message(secondary_player.name_player +
                                               " counter nullify offered.")
            else:
                await self.complete_nullify()
            self.delete_reaction()
